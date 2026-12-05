"""S7 analyzer (D-253). Usage: python3 analyze-s7.py <out-dir> [--selftest]

Applies the fixed S7 pass test to the files run-s7.sh writes:
(1) kit, per TCK run (run1-compatibility.json, run2-compatibility.json): zero MUST requirements FAIL, zero MUST
    requirements NOT TESTED on JSON-RPC, and every streaming MUST requirement PASS on JSON-RPC. A MUST requirement that
    the kit registers but never exercises on any transport (no test at all) is listed apart, as the kit's own gap.
    SHOULD, MAY and MANUAL results are listed and do not count.
(2) task types (probe.json): each of the four skills streams working, an artifact, completed, in order, over
    server-sent events, and reads back as completed; the input-required task finishes as completed on the same task.
"""
import json
import sys
from pathlib import Path

SKILLS = ("converse", "intake", "plan", "explain")


def kit(report: dict) -> tuple[bool, list[str]]:
    lines, ok = [], True
    reqs = report["per_requirement"]
    for rid, r in sorted(reqs.items()):
        if r["level"] != "MUST":
            continue
        on_rpc = r["transports"].get("jsonrpc")
        if r["status"] == "FAIL":
            ok = False
            lines.append(f"  MUST FAIL {rid}: {r['errors'][:1]}")
        elif r["status"] == "NOT TESTED" and (on_rpc == "NOT TESTED" or r.get("test_ids")):
            ok = False
            lines.append(f"  MUST NOT TESTED on JSON-RPC {rid}")
    stream = {rid: r["transports"].get("jsonrpc") for rid, r in reqs.items() if r["level"] == "MUST" and "STREAM" in rid}
    if not stream or any(v != "PASS" for v in stream.values()):
        ok = False
    gap = sorted(rid for rid, r in reqs.items() if r["level"] == "MUST" and r["status"] == "NOT TESTED" and not r.get("test_ids"))
    count = lambda lvl, st: sum(1 for r in reqs.values() if r["level"] == lvl and r["status"] == st)
    lines.append(f"  MUST: {count('MUST', 'PASS')} pass, {count('MUST', 'FAIL')} fail, {count('MUST', 'SKIPPED')} skipped "
                 f"(capability not declared or other transport), {count('MUST', 'MANUAL')} manual, "
                 f"{len(gap)} with no test in the kit: {', '.join(gap)}")
    lines.append(f"  streaming MUST on JSON-RPC: {stream}")
    lines.append(f"  SHOULD: {count('SHOULD', 'PASS')} pass, {count('SHOULD', 'FAIL')} fail (do not count)")
    return ok, lines


def in_order(events: list[dict], wanted: list[str]) -> bool:
    seq = [e["state"] if e["kind"] in ("status", "task") else e["kind"] for e in events]
    pos = 0
    for item in seq:
        if pos < len(wanted) and item == wanted[pos]:
            pos += 1
    return pos == len(wanted) and seq[-1] == wanted[-1]


def task_types(probe: dict) -> tuple[bool, list[str]]:
    lines, ok = [], True
    for skill in SKILLS:
        t = probe["types"][skill]
        good = in_order(t["events"], ["working", "artifact", "completed"]) and t["get_task_state"] == "completed"
        ok &= good
        lines.append(f"  {skill}: {'pass' if good else 'FAIL'} {[e.get('state', e['kind']) for e in t['events']]}")
    ir = probe["input_required"]
    good = (ir["first"][-1].get("state") == "input-required" and in_order(ir["second"], ["working", "artifact", "completed"])
            and ir["task_id_same"] and ir["get_task_state"] == "completed")
    ok &= good
    lines.append(f"  input-required then resume: {'pass' if good else 'FAIL'}")
    sends = [w for w in probe["wire"] if w["method"] == "SendStreamingMessage"]
    sse = len(sends) == 6 and all(w["content_type"].startswith("text/event-stream") for w in sends)
    ok &= sse
    lines.append(f"  wire: {len(sends)} SendStreamingMessage calls, all text/event-stream: {sse}")
    card = probe["card"]
    good = card["skills"] == list(SKILLS) and card["bindings"] == ["JSONRPC"] and card["streaming"] is True
    ok &= good
    lines.append(f"  card: {card}")
    return ok, lines


def selftest() -> None:
    rep = {"per_requirement": {
        "A": {"level": "MUST", "status": "PASS", "transports": {"jsonrpc": "PASS"}, "errors": [], "test_ids": ["t"]},
        "CORE-STREAM-001": {"level": "MUST", "status": "PASS", "transports": {"jsonrpc": "PASS"}, "errors": [], "test_ids": ["t"]},
        "G": {"level": "MUST", "status": "NOT TESTED", "transports": {}, "errors": [], "test_ids": []}}}
    assert kit(rep)[0]
    rep["per_requirement"]["B"] = {"level": "MUST", "status": "FAIL", "transports": {"jsonrpc": "FAIL"}, "errors": ["x"], "test_ids": ["t"]}
    assert not kit(rep)[0]
    ev = [{"kind": "task", "state": "submitted"}, {"kind": "status", "state": "working"}, {"kind": "artifact"},
          {"kind": "status", "state": "completed"}]
    assert in_order(ev, ["working", "artifact", "completed"])
    assert not in_order(ev[:3], ["working", "artifact", "completed"])
    print("selftest: ok")


def main() -> int:
    if "--selftest" in sys.argv:
        selftest()
        return 0
    out = Path(sys.argv[1])
    verdict_kit = {}
    for run in (1, 2):
        ok, lines = kit(json.loads((out / f"run{run}-compatibility.json").read_text()))
        verdict_kit[run] = ok
        print(f"Kit run {run}: {'pass' if ok else 'FAIL'}")
        print("\n".join(lines))
    ok2, lines = task_types(json.loads((out / "probe.json").read_text()))
    print(f"Task types: {'pass' if ok2 else 'FAIL'}")
    print("\n".join(lines))
    print(f"VERDICT run 1 (SUT as generated plus card): {'PASS' if verdict_kit[1] and ok2 else 'FAIL'}")
    print(f"VERDICT run 2 (plus the SDK option validate_input_modes): {'PASS' if verdict_kit[2] and ok2 else 'FAIL'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
