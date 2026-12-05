"""S2 runner and verdict (D-253). Usage: python3 run-s2.py <agent-python> <work-dir> [--selftest]

Runs the fixed S2 pass test with s2-agent.py, each step its own OS process:
(a) parallel: projects p1 and p2, each with its own store file, run at the same time; in each, 3 sessions at once,
    each a ParallelAgent of 6 sub-agents. Each session must hold 6 final replies, each project's ledger 18 lines,
    and neither file may hold a session of the other project.
(b) crash during an approval pause: p1-wait waits for approval while 2 slow parallel sessions run; SIGKILL once a
    sub-agent tool call of the busy sessions has happened; a new process checks integrity and approves; the gated
    tool has one ledger line.
(c) crash during parallel writes: p1-crash runs 6 sub-agents whose replies come 0.6 s apart; SIGKILL when 2 to 5
    final replies are stored; a new process checks integrity, resumes the invocation, ends with 6 final replies,
    and no sub-agent whose reply was stored before the crash has a second ledger line.
(d) restore stand-in: p1's store file is removed; a new process opens a store at the same path and runs a session
    seeded with a handoff text; the stub's request must contain that text.
"""
import json
import os
import signal
import sqlite3
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent


def cmd(py: str, work: Path, name: str, project: str, *args: str) -> list[str]:
    return [py, "-I", str(HERE / "s2-agent.py"), name, str(work / f"{project}.sqlite"),
            str(work / f"{project}-ledger.txt"), project, *args]


def last_json(text: str) -> dict:
    return json.loads(text.strip().splitlines()[-1])


def run(py: str, work: Path, name: str, project: str, *args: str) -> dict:
    done = subprocess.run(cmd(py, work, name, project, *args), capture_output=True, text=True, timeout=600)
    return last_json(done.stdout)


def ledger(work: Path, project: str) -> list[str]:
    f = work / f"{project}-ledger.txt"
    return f.read_text().splitlines() if f.exists() else []


def stored_finals(db: Path, session: str) -> list[str]:
    """Read-only look at the store from outside the agent process: sub-agents with a stored final reply."""
    try:
        with sqlite3.connect(f"file:{db}?mode=ro", uri=True, timeout=1) as c:
            rows = c.execute("SELECT event_data FROM events WHERE session_id = ?", (session,)).fetchall()
    except sqlite3.Error:
        return []
    out = []
    for (data,) in rows:
        parts = ((json.loads(data).get("content") or {}).get("parts") or [])
        out += [p["text"].split()[1] for p in parts if (p.get("text") or "").startswith("final")]
    return sorted(out)


def case_a(py: str, work: Path) -> tuple[bool, dict]:
    procs = {p: subprocess.Popen(cmd(py, work, "parallel", p), stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True)
             for p in ("p1", "p2")}
    res = {p: last_json(proc.communicate(timeout=600)[0]) for p, proc in procs.items()}
    inv = {p: run(py, work, "inventory", p) for p in ("p1", "p2")}
    ok = True
    for p in ("p1", "p2"):
        ok &= all(not r["errors"] for r in res[p]["runs"])
        ok &= all(len(v) == 6 for v in res[p]["stored_finals"].values()) and len(res[p]["stored_finals"]) == 3
        ok &= len(ledger(work, p)) == 18
        ok &= all(s.startswith(f"{p}-") for s in inv[p]["sessions"]) and inv[p]["integrity"] == "ok"
    return ok, {"finals": {p: {k: len(v) for k, v in res[p]["stored_finals"].items()} for p in res},
                "errors": {p: [r["errors"] for r in res[p]["runs"]] for p in res},
                "ledger_lines": {p: len(ledger(work, p)) for p in ("p1", "p2")}, "inventory": inv}


def case_b(py: str, work: Path) -> tuple[bool, dict]:
    proc = subprocess.Popen(cmd(py, work, "pause", "p1"), stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True)
    paused = json.loads(proc.stdout.readline())["paused"]
    proc.stdout.readline()  # busy sessions started
    before = len(ledger(work, "p1"))
    deadline = time.time() + 60
    while len(ledger(work, "p1")) == before and time.time() < deadline:
        time.sleep(0.05)
    os.kill(proc.pid, signal.SIGKILL)
    code = proc.wait()
    busy_lines = len(ledger(work, "p1")) - before
    pend = paused["pending"][0] if paused["pending"] else ""
    ans = run(py, work, "answer", "p1", pend)
    gated = ledger(work, "p1").count("gated p1-wait")
    ok = code == -signal.SIGKILL and bool(pend) and ans["integrity"] == "ok" and not ans["errors"] and bool(ans["finals"]) and gated == 1
    return ok, {"exit": code, "busy_tool_lines_at_kill": busy_lines, "answer": ans, "gated_lines": gated}


def case_c(py: str, work: Path) -> tuple[bool, dict]:
    db = work / "p1.sqlite"
    proc = subprocess.Popen(cmd(py, work, "slowpar", "p1"), stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    deadline = time.time() + 60
    while len(stored_finals(db, "p1-crash")) < 2 and time.time() < deadline:
        time.sleep(0.02)
    os.kill(proc.pid, signal.SIGKILL)
    code = proc.wait()
    at_kill = stored_finals(db, "p1-crash")
    res = run(py, work, "resume", "p1")
    lines = ledger(work, "p1")
    per_agent = {f"sub{i}": lines.count(f"work p1-crash sub{i}") for i in range(6)}
    ok = (code == -signal.SIGKILL and 2 <= len(at_kill) <= 5 and res["integrity"] == "ok" and not res["errors"]
          and len(set(s.split()[1] for s in res["stored_finals"])) == 6 and len(res["stored_finals"]) == 6
          and all(per_agent[a] == 1 for a in at_kill))
    return ok, {"exit": code, "finals_at_kill": at_kill, "resume": res, "work_lines_per_agent": per_agent}


def case_d(py: str, work: Path) -> tuple[bool, dict]:
    db = work / "p1.sqlite"
    for f in (db, Path(f"{db}-journal")):
        f.unlink(missing_ok=True)
    removed = not db.exists()
    res = run(py, work, "restore", "p1")
    first = [x for x in ledger(work, "p1") if x.startswith("first-request")]
    ok = removed and not res["errors"] and first == ["first-request handoff-seen=True"]
    return ok, {"store_removed": removed, "first_request": first, "restore": res}


def selftest() -> None:
    assert last_json('noise\n{"a": 1}\n') == {"a": 1}
    print("selftest: ok")


def main() -> int:
    if "--selftest" in sys.argv:
        selftest()
        return 0
    py, work = sys.argv[1], Path(sys.argv[2])
    work.mkdir(parents=True, exist_ok=True)
    report, verdicts = {}, {}
    for name, case in (("a", case_a), ("b", case_b), ("c", case_c), ("d", case_d)):
        verdicts[name], report[name] = case(py, work)
        print(f"({name}) {'pass' if verdicts[name] else 'FAIL'}: {json.dumps(report[name])[:900]}")
    (work / "report.json").write_text(json.dumps(report, indent=1))
    n = sum(verdicts.values())
    print(f"VERDICT: {'PASS' if n == 4 else 'FAIL'} ({n} of 4 cases)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
