"""S1 runner and verdict (D-253). Usage: python3 run-s1.py <agent-python> <work-dir> [--selftest]

Runs the fixed S1 pass test. For each of 3 conversations (A approved, B rejected, C one ungated call then
approved), every step is its own OS process of s1-agent.py on one SQLite store file:
  1 start (stops at the approval request); 2, 3, 4 check the pending call, then SIGKILL;
  5 answer; 6 the same answer again; 7 resume the last invocation by its id.
A conversation passes when (1) the pending call is unchanged after each restart and the gated tool has no ledger
line before the answer, (2) the answer completes the run with a final reply, (3) the gated tool has exactly one
ledger line when approved and none when rejected, C's ungated line stays at one, (4) steps 6 and 7 add no line.
"""
import json
import os
import signal
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
CONVS = {"A": "yes", "B": "no", "C": "yes"}


def step(py: str, work: Path, name: str, conv: str, *args: str) -> dict:
    cmd = [py, "-I", str(HERE / "s1-agent.py"), name, str(work / "s1.db"), str(work / "ledger.txt"), conv, *args]
    if name != "check":
        done = subprocess.run(cmd, capture_output=True, text=True, timeout=300)
        return json.loads(done.stdout.strip().splitlines()[-1])
    proc = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True)
    row = json.loads(proc.stdout.readline())
    os.kill(proc.pid, signal.SIGKILL)
    row["exit"] = proc.wait()
    return row


def count(work: Path, kind: str, conv: str) -> int:
    f = work / "ledger.txt"
    return f.read_text().splitlines().count(f"{kind} {conv}") if f.exists() else 0


def judge(conv: str, decision: str, s: dict) -> list[str]:
    """Returns the failed conditions; empty means the conversation passes."""
    fails = []
    pend = [p["id"] for p in s["start"]["pending"] if p["original"] == "apply_change"]
    if len(pend) != 1:
        fails.append("start: not exactly one pending approval")
    if any(c["open_pending"] != pend or c["exit"] != -signal.SIGKILL for c in s["checks"]) or any(s["gated_before"]):
        fails.append("(1) pending call changed over a restart, or gated line before the answer")
    if not s["answer"].get("final") or s["answer"].get("open_pending_after"):
        fails.append("(2) answer did not complete the run")
    if s["gated_after_answer"] != (1 if decision == "yes" else 0) or (conv == "C" and s["note_final"] != 1):
        fails.append("(3) wrong ledger count after the answer")
    if s["gated_final"] != s["gated_after_answer"] or (conv == "C" and s["note_final"] != s["note_after_answer"]):
        fails.append("(4) repeated answer or resume added a ledger line")
    return fails


def selftest() -> None:
    k = -signal.SIGKILL
    good = {"start": {"pending": [{"id": "p", "original": "apply_change"}]},
            "checks": [{"open_pending": ["p"], "exit": k}] * 3, "gated_before": [0, 0, 0, 0],
            "answer": {"final": ["x"], "open_pending_after": []}, "gated_after_answer": 1, "gated_final": 1,
            "note_after_answer": 1, "note_final": 1}
    assert judge("C", "yes", good) == []
    assert judge("B", "no", good) != []
    assert judge("A", "yes", {**good, "gated_final": 2}) != []
    print("selftest: ok")


def main() -> int:
    if "--selftest" in sys.argv:
        selftest()
        return 0
    py, work = sys.argv[1], Path(sys.argv[2])
    work.mkdir(parents=True, exist_ok=True)
    report, passed = {}, 0
    for conv, decision in CONVS.items():
        s = {"start": step(py, work, "start", conv)}
        pid = (s["start"].get("pending") or [{}])[0].get("id", "")
        s["gated_before"] = [count(work, "gated", conv)]
        s["checks"] = []
        for _ in range(3):
            s["checks"].append(step(py, work, "check", conv))
            s["gated_before"].append(count(work, "gated", conv))
        s["answer"] = step(py, work, "answer", conv, decision, pid)
        s["gated_after_answer"], s["note_after_answer"] = count(work, "gated", conv), count(work, "note", conv)
        s["answer_again"] = step(py, work, "answer", conv, decision, pid)
        inv = (s["answer"].get("invocations") or [""])[-1]
        s["resume"] = step(py, work, "resume", conv, inv)
        s["gated_final"], s["note_final"] = count(work, "gated", conv), count(work, "note", conv)
        s["fails"] = judge(conv, decision, s)
        passed += not s["fails"]
        report[conv] = s
        print(f"{conv} ({decision}): {'pass' if not s['fails'] else 'FAIL ' + '; '.join(s['fails'])} | "
              f"gated lines {s['gated_final']}, note lines {s['note_final']}, "
              f"repeat answer: {s['answer_again']}, resume: {s['resume']}")
    (work / "report.json").write_text(json.dumps(report, indent=1))
    print(f"VERDICT: {'PASS' if passed == len(CONVS) else 'FAIL'} ({passed} of {len(CONVS)} conversations)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
