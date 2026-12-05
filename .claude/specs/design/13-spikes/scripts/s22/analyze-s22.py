"""S22 analyzer (D-253). Usage: python3 analyze-s22.py <work-dir> [--selftest]

Reads the probe log and the run outputs of run-s22.sh and applies the fixed pass test of S22:
per run, (1) a session.prompt signal with the session id comes before its first tool.execute.before,
and (2) the hook held the first tool call, and the command printed a start time after the hold ended.
Prints one line per run and a verdict: PASS only when all 23 runs pass; a run with no tool call is UNPROVED.
"""
import json
import re
import sys
from pathlib import Path

EXPECTED_RUNS = 23


def judge(log_rows, outputs):
    """log_rows: list of probe records; outputs: {tag: text}. Returns (lines, verdict)."""
    lines, passed, unproved = [], 0, 0
    for n in range(1, EXPECTED_RUNS + 1):
        tag = f"RUN{n}"
        start = next((r for r in log_rows if r["kind"] == "tool.before.start" and r.get("tag") == tag), None)
        if start is None:
            unproved += 1
            lines.append(f"{tag}: UNPROVED (no tool call seen)")
            continue
        sid = start["sessionID"]
        end = next((r for r in log_rows if r["kind"] == "tool.before.end" and r["sessionID"] == sid and r["t"] >= start["t"]), None)
        prev_after = max((r["t"] for r in log_rows if r["kind"] == "tool.after" and r["sessionID"] == sid and r["t"] < start["t"]), default=0)
        prompt = [r for r in log_rows if r["kind"] == "session.prompt" and r["sessionID"] == sid and prev_after < r["t"] < start["t"]]
        m = re.search(rf"{tag} ([0-9]+\.[0-9]+)", outputs.get(tag, ""))
        cmd_ms = float(m.group(1)) * 1000 if m else None
        signal_ok = bool(prompt)
        hold_ok = bool(start.get("first")) and end is not None and cmd_ms is not None and cmd_ms >= end["t"]
        ok = signal_ok and hold_ok
        passed += ok
        lead = start["t"] - prompt[-1]["t"] if prompt else None
        lines.append(f"{tag}: {'PASS' if ok else 'FAIL'} signal={signal_ok} lead_ms={lead} hold={hold_ok} first={start.get('first')}")
    if unproved:
        verdict = f"UNPROVED ({unproved} runs with no tool call)"
    elif passed == EXPECTED_RUNS:
        verdict = "PASS"
    else:
        verdict = f"FAIL ({EXPECTED_RUNS - passed} runs failed)"
    return lines, f"S22: {verdict}, {passed} of {EXPECTED_RUNS} runs pass"


def selftest():
    good = [
        {"t": 100, "kind": "session.prompt", "sessionID": "a"},
        {"t": 200, "kind": "tool.before.start", "sessionID": "a", "first": True, "tag": "RUN1"},
        {"t": 2200, "kind": "tool.before.end", "sessionID": "a", "first": True},
    ]
    lines, _ = judge(good, {"RUN1": "RUN1 2.3"})
    assert lines[0].startswith("RUN1: PASS"), lines[0]
    lines, _ = judge(good, {"RUN1": "RUN1 2.1"})  # command started before the hold ended
    assert lines[0].startswith("RUN1: FAIL"), lines[0]
    lines, _ = judge(good[1:], {"RUN1": "RUN1 2.3"})  # no prompt signal
    assert lines[0].startswith("RUN1: FAIL"), lines[0]
    _, verdict = judge([], {})
    assert verdict.startswith("S22: UNPROVED"), verdict
    print("selftest: ok")


def main():
    if "--selftest" in sys.argv:
        selftest()
        return
    work = Path(sys.argv[1])
    log = work / "proj/.opencode/plugins/.s22-log.jsonl"
    rows = [json.loads(l) for l in log.read_text().splitlines() if l.strip()]
    outputs = {p.stem.replace("run-", ""): p.read_text(errors="ignore") for p in (work / "out").glob("run-RUN*.txt")}
    lines, verdict = judge(rows, outputs)
    print("\n".join(lines))
    print(verdict)


if __name__ == "__main__":
    main()
