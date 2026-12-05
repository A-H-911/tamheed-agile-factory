"""S8 analyzer (D-253). Usage: python3 analyze-s8.py <out-dir> [--selftest]

Applies the fixed S8 pass test to contract.json and wire.jsonl from run-s8.sh:
(1) 7 of 7 contract tests pass in both forms (modern 2026-07-28, legacy 2025-11-25);
(2) the tool list and every call payload are the same in both forms;
(3) wire proof: the legacy initialize response carries an Mcp-Session-Id, no response to a 2026-07-28 request
    carries one, and the auto-mode client lands on 2026-07-28.
"""
import json
import sys
from pathlib import Path


def judge(report: dict, wire: list[dict]) -> tuple[bool, list[str]]:
    lines = []
    m, l = report["modern"], report["legacy"]
    c1 = all(m["tests"].values()) and all(l["tests"].values()) and len(m["tests"]) == len(l["tests"]) == 7
    lines.append(f"(1) tests: modern {sum(m['tests'].values())} of 7, legacy {sum(l['tests'].values())} of 7, "
                 f"versions {m['protocol_version']} and {l['protocol_version']}")
    same = {k: m["results"][k] == l["results"][k] for k in m["results"]}
    c2 = m["listing"] == l["listing"] and all(same.values())
    lines.append(f"(2) same listing: {m['listing'] == l['listing']}; same payloads: {same}")
    init = [r for r in wire if r.get("method") == "initialize"]
    modern = [r for r in wire if r.get("req_protocol_version") == "2026-07-28"]
    c3 = (m["protocol_version"] == "2026-07-28" and l["protocol_version"] == "2025-11-25"
          and bool(init) and all(r["resp_session_id"] for r in init)
          and bool(modern) and not any(r["resp_session_id"] or r["req_session_id"] for r in modern)
          and report["auto_protocol_version"] == "2026-07-28")
    lines.append(f"(3) wire: {len(init)} initialize with session id {[r['resp_session_id'] for r in init]}; "
                 f"{len(modern)} requests at 2026-07-28, none with a session id: "
                 f"{not any(r['resp_session_id'] or r['req_session_id'] for r in modern)}; "
                 f"auto lands on {report['auto_protocol_version']}")
    return c1 and c2 and c3, lines


def selftest() -> None:
    t = {k: True for k in ("list", "read", "write", "stale_write", "no_args", "unknown_tool", "missing_arg")}
    form = lambda v: {"protocol_version": v, "listing": [1], "results": {"read": {"x": 1}}, "tests": dict(t)}
    rep = {"modern": form("2026-07-28"), "legacy": form("2025-11-25"), "auto_protocol_version": "2026-07-28"}
    wire = [{"method": "initialize", "resp_session_id": True, "req_session_id": False},
            {"method": "tools/list", "req_protocol_version": "2026-07-28", "resp_session_id": False, "req_session_id": False}]
    assert judge(rep, wire)[0]
    wire[1]["resp_session_id"] = True
    assert not judge(rep, wire)[0]
    wire[1]["resp_session_id"] = False
    rep["legacy"]["results"]["read"] = {"x": 2}
    assert not judge(rep, wire)[0]
    print("selftest: ok")


def main() -> int:
    if "--selftest" in sys.argv:
        selftest()
        return 0
    out = Path(sys.argv[1])
    report = json.loads((out / "contract.json").read_text())
    wire = [json.loads(x) for x in (out / "wire.jsonl").read_text().splitlines() if x.strip()]
    ok, lines = judge(report, wire)
    print("\n".join(lines))
    print(f"VERDICT: {'PASS' if ok else 'FAIL'} (versions {report['versions']})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
