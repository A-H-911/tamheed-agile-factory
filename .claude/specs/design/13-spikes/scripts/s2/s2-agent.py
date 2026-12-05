"""S2 agent process (D-253). Usage: python3 s2-agent.py <step> <db> <ledger> <project> [args...]

One step of the S2 test, run as its own OS process by run-s2.py. Every store is google-adk's SqliteSessionService,
one file per project; the model is a stub with no network that decides only from the request history; each side
effect is one line in <ledger>, outside the store.
  parallel             3 sessions at once, each a ParallelAgent of 6 sub-agents (one tool call, one final reply each)
  pause                session "<project>-wait" stops at an approval request; then 2 slow parallel sessions run
                       until run-s2.py kills the process
  answer <id>          integrity check, then approve call <id> in "<project>-wait"
  slowpar              session "<project>-crash": 6 sub-agents whose final replies come 0.6 s apart (killed mid-run)
  resume               integrity check, then resume the last invocation of "<project>-crash" by its id
  restore              a new store at the same path; a session seeded with a handoff text in its state
  inventory            the session ids in this store file
Each step prints JSON lines; the last line is the step's result.
"""
import asyncio
import json
import sqlite3
import sys
from typing import AsyncGenerator

from google.adk.agents import LlmAgent, ParallelAgent
from google.adk.apps import App, ResumabilityConfig
from google.adk.models.base_llm import BaseLlm
from google.adk.models.llm_request import LlmRequest
from google.adk.models.llm_response import LlmResponse
from google.adk.runners import Runner
from google.adk.sessions.sqlite_session_service import SqliteSessionService
from google.adk.tools import FunctionTool
from google.genai import types

APP, USER, SUBAGENTS = "s2", "u1", 6
CONFIRM = "adk_request_confirmation"
HANDOFF = "handoff H-7: resume the plan for item I-1 at step 3"
LEDGER = ""


def ledger(line: str) -> None:
    with open(LEDGER, "a") as f:
        f.write(line + "\n")


def work(session: str, agent: str) -> dict:
    """One sub-agent's side effect."""
    ledger(f"work {session} {agent}")
    return {"done": agent}


def apply_change(session: str) -> dict:
    """The approval-gated action."""
    ledger(f"gated {session}")
    return {"applied": session}


class Stub(BaseLlm):
    """Call the agent's one tool, then reply. Decides from the request history only."""
    agent: str = ""
    tool: str = "work"
    delay: float = 0.0

    async def generate_content_async(self, llm_request: LlmRequest, stream: bool = False) -> AsyncGenerator[LlmResponse, None]:
        contents = llm_request.contents or []
        session = next((p.text for c in contents for p in (c.parts or []) if p.text and c.role == "user"), "")
        last = contents[-1] if contents else None
        done = [p.function_response for p in (last.parts or []) if p.function_response and p.function_response.name == self.tool] if last else []
        si = str(llm_request.config.system_instruction or "") if llm_request.config else ""
        if self.agent == "resumer" and len(contents) == 1:  # the first request of the restored session
            ledger(f"first-request handoff-seen={HANDOFF in si}")
        if done:
            await asyncio.sleep(self.delay)
            reply = types.Part(text=f"final {self.agent} handoff-seen={HANDOFF in si}")
        else:
            args = {"session": session} | ({"agent": self.agent} if self.tool == "work" else {})
            reply = types.Part(function_call=types.FunctionCall(name=self.tool, args=args))
        yield LlmResponse(content=types.Content(role="model", parts=[reply]))


def team(delays: list[float]) -> ParallelAgent:
    subs = [LlmAgent(name=f"sub{i}", model=Stub(model="stub", agent=f"sub{i}", delay=d),
                     instruction="Do your part.", tools=[FunctionTool(work)]) for i, d in enumerate(delays)]
    return ParallelAgent(name="team", sub_agents=subs)


def runner(db: str, root) -> Runner:
    app = App(name=APP, root_agent=root, resumability_config=ResumabilityConfig(is_resumable=True))
    return Runner(app=app, session_service=SqliteSessionService(db_path=db))


def approver() -> LlmAgent:
    return LlmAgent(name="approver", model=Stub(model="stub", agent="approver", tool="apply_change"),
                    instruction="Apply after approval.", tools=[FunctionTool(apply_change, require_confirmation=True)])


def integrity(db: str) -> str:
    with sqlite3.connect(db) as c:
        return c.execute("PRAGMA integrity_check").fetchone()[0]


async def run(r: Runner, sid: str, **kw) -> dict:
    out = {"session": sid, "finals": [], "pending": [], "errors": [], "invocations": []}
    try:
        async for e in r.run_async(user_id=USER, session_id=sid, **kw):
            if e.invocation_id and e.invocation_id not in out["invocations"]:
                out["invocations"].append(e.invocation_id)
            out["pending"] += [c.id for c in e.get_function_calls() if c.name == CONFIRM]
            if e.content and e.content.parts:
                out["finals"] += [p.text for p in e.content.parts if p.text and p.text.startswith("final")]
            if e.error_code:
                out["errors"].append(f"{e.error_code}: {e.error_message}")
    except Exception as ex:  # an SDK error is a result
        out["errors"].append(f"{type(ex).__name__}: {str(ex)[:200]}")
    return out


async def stored_finals(r: Runner, sid: str) -> list[str]:
    s = await r.session_service.get_session(app_name=APP, user_id=USER, session_id=sid)
    return sorted(p.text for e in s.events if e.content for p in (e.content.parts or []) if p.text and p.text.startswith("final"))


async def new_session(r: Runner, sid: str, state: dict | None = None) -> None:
    await r.session_service.create_session(app_name=APP, user_id=USER, session_id=sid, state=state)


def msg(text: str) -> types.Content:
    return types.Content(role="user", parts=[types.Part(text=text)])


async def main(step: str, db: str, project: str, args: list[str]) -> dict:
    if step == "parallel":
        r = runner(db, team([0.05] * SUBAGENTS))
        sids = [f"{project}-par{i}" for i in range(3)]
        for sid in sids:
            await new_session(r, sid)
        runs = await asyncio.gather(*(run(r, sid, new_message=msg(sid)) for sid in sids))
        return {"runs": runs, "stored_finals": {sid: await stored_finals(r, sid) for sid in sids}}
    if step == "pause":
        sid = f"{project}-wait"
        ra = runner(db, approver())
        await new_session(ra, sid)
        first = await run(ra, sid, new_message=msg(sid))
        print(json.dumps({"paused": first}), flush=True)
        rb = runner(db, team([2.0] * SUBAGENTS))
        busy = [f"{project}-busy{i}" for i in range(2)]
        for b in busy:
            await new_session(rb, b)
        print(json.dumps({"busy_started": busy}), flush=True)
        await asyncio.gather(*(run(rb, b, new_message=msg(b)) for b in busy))
        return {"not_killed": True}
    if step == "answer":
        check = integrity(db)
        r = runner(db, approver())
        fr = types.FunctionResponse(id=args[0], name=CONFIRM, response={"confirmed": True})
        out = await run(r, f"{project}-wait", new_message=types.Content(role="user", parts=[types.Part(function_response=fr)]))
        return {"integrity": check, **out}
    if step == "slowpar":
        r = runner(db, team([0.6 * (i + 1) for i in range(SUBAGENTS)]))
        await new_session(r, f"{project}-crash")
        return await run(r, f"{project}-crash", new_message=msg(f"{project}-crash"))
    if step == "resume":
        check = integrity(db)
        r = runner(db, team([0.05] * SUBAGENTS))
        sid = f"{project}-crash"
        s = await r.session_service.get_session(app_name=APP, user_id=USER, session_id=sid)
        before = await stored_finals(r, sid)
        inv = [e.invocation_id for e in s.events if e.invocation_id][-1]
        out = await run(r, sid, invocation_id=inv)
        return {"integrity": check, "finals_before": before, "invocation": inv, **out,
                "stored_finals": await stored_finals(r, sid)}
    if step == "restore":
        r = runner(db, LlmAgent(name="resumer", model=Stub(model="stub", agent="resumer"),
                                instruction="Resume from this handoff: {handoff}", tools=[FunctionTool(work)]))
        sid = f"{project}-after-restore"
        await new_session(r, sid, state={"handoff": HANDOFF})
        return await run(r, sid, new_message=msg(sid))
    if step == "inventory":
        r = runner(db, approver())
        listed = await r.session_service.list_sessions(app_name=APP, user_id=USER)
        return {"integrity": integrity(db), "sessions": sorted(s.id for s in listed.sessions)}
    raise SystemExit(f"unknown step {step}")


if __name__ == "__main__":
    step, db, LEDGER, project = sys.argv[1:5]
    print(json.dumps(asyncio.run(main(step, db, project, sys.argv[5:]))), flush=True)
