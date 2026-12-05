"""S1 agent process (D-253). Usage: python3 s1-agent.py <step> <db> <ledger> <conv> [args...]

One step of one conversation, run as its own OS process by run-s1.py:
  start                 create the session, send the user message, stop at the approval request
  check                 open the store, print the pending approval call, then wait to be killed
  answer <yes|no> <id>  send the decision as the function response to call <id>
  resume <invocation>   resume the invocation by its id, with no new message
Each step prints one JSON line. The agent uses google-adk's SQLite session store, a resumable App, a stub model
with no network, and an approval-gated tool whose side effect is one line in <ledger>, outside the store.
"""
import asyncio
import json
import sys
import time
from typing import AsyncGenerator

from google.adk.agents import LlmAgent
from google.adk.apps import App, ResumabilityConfig
from google.adk.models.base_llm import BaseLlm
from google.adk.models.llm_request import LlmRequest
from google.adk.models.llm_response import LlmResponse
from google.adk.runners import Runner
from google.adk.sessions.sqlite_session_service import SqliteSessionService
from google.adk.tools import FunctionTool
from google.genai import types

APP, USER = "s1", "u1"
CONFIRM = "adk_request_confirmation"
LEDGER = ""


def ledger(line: str) -> None:
    with open(LEDGER, "a") as f:
        f.write(line + "\n")


def note(conv: str) -> dict:
    """An ungated tool with a side effect."""
    ledger(f"note {conv}")
    return {"noted": conv}


def apply_change(conv: str) -> dict:
    """The approval-gated action."""
    ledger(f"gated {conv}")
    return {"applied": conv}


class StubModel(BaseLlm):
    """Decides only from the request history, so a restart cannot change its answer."""

    async def generate_content_async(self, llm_request: LlmRequest, stream: bool = False) -> AsyncGenerator[LlmResponse, None]:
        contents = llm_request.contents or []
        user_text = next((p.text for c in contents for p in (c.parts or []) if p.text and c.role == "user"), "")
        conv = user_text.removeprefix("conv=")
        last = contents[-1] if contents else None
        responses = [p.function_response for p in (last.parts or []) if p.function_response] if last else []
        names = [r.name for r in responses]
        if "apply_change" in names:
            reply = types.Part(text=f"final {conv}: {json.dumps(responses[names.index('apply_change')].response)}")
        elif "note" in names or conv in ("A", "B"):
            reply = types.Part(function_call=types.FunctionCall(name="apply_change", args={"conv": conv}))
        else:
            reply = types.Part(function_call=types.FunctionCall(name="note", args={"conv": conv}))
        yield LlmResponse(content=types.Content(role="model", parts=[reply]))


def runner(db: str) -> Runner:
    agent = LlmAgent(name="approver", model=StubModel(model="stub"), instruction="Apply changes after approval.",
                     tools=[FunctionTool(note), FunctionTool(apply_change, require_confirmation=True)])
    app = App(name=APP, root_agent=agent, resumability_config=ResumabilityConfig(is_resumable=True))
    return Runner(app=app, session_service=SqliteSessionService(db_path=db))


def summarize(events) -> dict:
    out = {"pending": [], "final": [], "invocations": [], "errors": []}
    for e in events:
        if e.invocation_id and e.invocation_id not in out["invocations"]:
            out["invocations"].append(e.invocation_id)
        for c in e.get_function_calls():
            if c.name == CONFIRM:
                out["pending"].append({"id": c.id, "original": c.args.get("originalFunctionCall", {}).get("name")})
        if e.content and e.content.parts:
            out["final"] += [p.text for p in e.content.parts if p.text and e.author != "user"]
        if e.error_code or e.error_message:
            out["errors"].append(f"{e.error_code}: {e.error_message}")
    return out


async def run(r: Runner, conv: str, **kw) -> dict:
    events = [e async for e in r.run_async(user_id=USER, session_id=conv, **kw)]
    return summarize(events)


async def open_pending(r: Runner, conv: str) -> list[str]:
    """Approval calls in the stored session that have no function response yet."""
    s = await r.session_service.get_session(app_name=APP, user_id=USER, session_id=conv)
    calls = [c.id for e in s.events for c in e.get_function_calls() if c.name == CONFIRM]
    answered = {fr.id for e in s.events for fr in e.get_function_responses() if fr.name == CONFIRM}
    return [c for c in calls if c not in answered]


async def main(step: str, db: str, conv: str, args: list[str]) -> dict:
    r = runner(db)
    if step == "start":
        await r.session_service.create_session(app_name=APP, user_id=USER, session_id=conv)
        msg = types.Content(role="user", parts=[types.Part(text=f"conv={conv}")])
        return await run(r, conv, new_message=msg)
    if step == "check":
        return {"open_pending": await open_pending(r, conv)}
    if step == "answer":
        decision, call_id = args[0] == "yes", args[1]
        msg = types.Content(role="user", parts=[types.Part(function_response=types.FunctionResponse(
            id=call_id, name=CONFIRM, response={"confirmed": decision}))])
        out = await run(r, conv, new_message=msg)
        out["open_pending_after"] = await open_pending(r, conv)
        return out
    if step == "resume":
        return await run(r, conv, invocation_id=args[0])
    raise SystemExit(f"unknown step {step}")


if __name__ == "__main__":
    step, db, LEDGER, conv = sys.argv[1:5]
    try:
        result = asyncio.run(main(step, db, conv, sys.argv[5:]))
    except Exception as e:  # an SDK refusal is a result, not a crash of the harness
        result = {"raised": type(e).__name__, "message": str(e)[:300]}
    print(json.dumps(result), flush=True)
    if step == "check":
        time.sleep(3600)  # wait here until run-s1.py kills this process with SIGKILL
