"""Check the consumer-agent coverage grid and render grid.md.

Usage (from any folder):
    uv run -q --with pyyaml python3 grid.py            # check, then render
    uv run -q --with pyyaml python3 grid.py check      # check only
    uv run -q --with pyyaml python3 grid.py render     # check, then render
    uv run -q --with pyyaml python3 grid.py --selftest # feed bad rows, expect errors
Exit status is 1 on any error.
"""

import re
import sys
from collections import Counter
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
STATUSES = ("ruled", "spike", "open", "na")
CARRIER_KEYS = {"surface", "ref", "status", "spike", "gap", "reason"}
ROW_KEYS = {"id", "name", "phase", "sources"}
GAP_ROW = re.compile(r"^\|\s*(G-\d{2})\s*\|", re.MULTILINE)


def gap_ids_from(text: str) -> set[str]:
    """Gap ids from the first cell of each markdown table row."""
    return set(GAP_ROW.findall(text))


def as_list(value: object) -> list:
    return value if isinstance(value, list) else [value]


def check_carrier(where: str, c: object, surfaces: set, spike_ids: set, gap_ids: set) -> list[str]:
    errors = []
    if not isinstance(c, dict):
        return [f"{where}: carrier is not a mapping"]
    extra = set(c) - CARRIER_KEYS
    if extra:
        errors.append(f"{where}: unknown keys {sorted(extra)}")
    if c.get("surface") not in surfaces:
        errors.append(f"{where}: unknown surface {c.get('surface')!r}")
    status = c.get("status")
    if status not in STATUSES:
        return errors + [f"{where}: unknown status {status!r}"]
    if status in ("ruled", "spike") and not c.get("ref"):
        errors.append(f"{where}: {status} carrier needs a ref")
    if status == "spike":
        names = as_list(c.get("spike")) if c.get("spike") else []
        if not names:
            errors.append(f"{where}: spike carrier needs a spike")
        errors += [f"{where}: unknown spike {n!r}" for n in names if n not in spike_ids]
    if status == "open":
        gap = c.get("gap")
        if not gap:
            errors.append(f"{where}: open carrier needs a gap")
        elif gap not in gap_ids:
            errors.append(f"{where}: gap {gap} is not in gaps.md")
    if status == "na" and not c.get("reason"):
        errors.append(f"{where}: na carrier needs a reason")
    return errors


def check(data: dict, gap_ids: set[str]) -> list[str]:
    """Return a list of error strings. Empty means the grid is valid."""
    errors = []
    surfaces = set(data.get("surfaces") or {})
    hosts = data.get("hosts") or []
    phases = data.get("phases") or []
    spike_ids = set(data.get("spikes") or []) | set(data.get("host_tests") or {})
    seen = set()
    for i, row in enumerate(data.get("rows") or []):
        rid = row.get("id", f"row {i + 1}")
        if not re.fullmatch(r"C-\d{2}", str(rid)):
            errors.append(f"{rid}: id must look like C-01")
        if rid in seen:
            errors.append(f"{rid}: duplicate id")
        seen.add(rid)
        extra = set(row) - ROW_KEYS - set(hosts)
        if extra:
            errors.append(f"{rid}: unknown keys {sorted(extra)}")
        if not row.get("name"):
            errors.append(f"{rid}: missing name")
        if row.get("phase") not in phases:
            errors.append(f"{rid}: unknown phase {row.get('phase')!r}")
        if not isinstance(row.get("sources"), list) or not row.get("sources"):
            errors.append(f"{rid}: sources must be a non-empty list")
        for host in hosts:
            carriers = row.get(host)
            if not isinstance(carriers, list) or not carriers:
                errors.append(f"{rid}: host {host} has no carriers")
                continue
            for j, c in enumerate(carriers):
                errors += check_carrier(f"{rid} {host} #{j + 1}", c, surfaces, spike_ids, gap_ids)
    return errors


def summary(data: dict) -> tuple[dict, dict, list]:
    """Counts per status and per surface for each host, and weak rows."""
    hosts = data["hosts"]
    by_status = {h: Counter() for h in hosts}
    by_surface = {h: Counter() for h in hosts}
    weak = []
    for row in data["rows"]:
        statuses = set()
        for h in hosts:
            for c in row[h]:
                by_status[h][c["status"]] += 1
                by_surface[h][c["surface"]] += 1
                statuses.add(c["status"])
        if statuses <= {"open", "na"}:
            weak.append(row)
    return by_status, by_surface, weak


def cell(text: object) -> str:
    return str(text).replace("|", "\\|")


def show(c: dict) -> str:
    if c["status"] == "spike":
        tail = f"spike {', '.join(as_list(c['spike']))}"
    elif c["status"] == "open":
        tail = f"open {c['gap']}"
    else:
        tail = c["status"]
    body = c.get("ref") or c.get("reason")
    return cell(f"{c['surface']}: {body} [{tail}]")


def render(data: dict, by_status: dict, by_surface: dict, weak: list) -> str:
    hosts = data["hosts"]
    lines = [
        "# Consumer-agent coverage grid",
        "",
        "Generated by `grid.py` from `grid.yaml`. Do not edit this file by hand.",
        "Each row is one consumer mechanic. Each cell lists the carriers of one host as `surface: citation [status]`.",
        "**ruled**: the cited ruled text states the behaviour, and the host has a surface of that kind.",
        "**spike**: it rests on a host behaviour that a PD H.4 spike or a host-facts hands-on test (HT-...) must prove.",
        "**open**: no ruled text states it; the gap id points into `gaps.md`. **na**: the host has no such surface.",
        "",
        "## Counts",
        "",
        f"Rows: {len(data['rows'])}.",
        "",
        "| Status | " + " | ".join(hosts) + " |",
        "|---|" + "---|" * len(hosts),
    ]
    for s in STATUSES:
        lines.append(f"| {s} | " + " | ".join(str(by_status[h][s]) for h in hosts) + " |")
    lines += ["", "| Surface | " + " | ".join(hosts) + " |", "|---|" + "---|" * len(hosts)]
    for s in data["surfaces"]:
        lines.append(f"| {s} | " + " | ".join(str(by_surface[h][s]) for h in hosts) + " |")
    lines += ["", "Rows whose carriers are only open or na:", ""]
    lines += [f"- {r['id']} {r['name']}" for r in weak] or ["- none"]
    lines += ["", "Surfaces:", ""]
    lines += [f"- **{k}**: {v}" for k, v in data["surfaces"].items()]
    for phase in data["phases"]:
        rows = [r for r in data["rows"] if r["phase"] == phase]
        if not rows:
            continue
        lines += ["", f"## {phase}", "", "| Id | Mechanic | Claude Code | OpenCode |", "|---|---|---|---|"]
        for r in rows:
            cells = ["<br>".join(show(c) for c in r[h]) for h in hosts]
            lines.append(f"| {r['id']} | {cell(r['name'])} | " + " | ".join(cells) + " |")
    return "\n".join(lines) + "\n"


def selftest() -> None:
    base = {
        "surfaces": {"hooks": "x", "mcp": "y"},
        "hosts": ["claude_code", "opencode"],
        "phases": ["work"],
        "spikes": ["S3"],
        "host_tests": {"HT-OC-1": "z"},
        "rows": [],
    }
    good = {"id": "C-01", "name": "n", "phase": "work", "sources": ["PD F.4"],
            "claude_code": [{"surface": "hooks", "ref": "PD F.4", "status": "ruled"}],
            "opencode": [{"surface": "hooks", "ref": "r", "status": "spike", "spike": ["S3", "HT-OC-1"]}]}
    assert check({**base, "rows": [good]}, set()) == []
    bad_cases = {
        "has no carriers": {**good, "opencode": []},
        "unknown surface": {**good, "claude_code": [{"surface": "nope", "ref": "r", "status": "ruled"}]},
        "unknown status": {**good, "claude_code": [{"surface": "hooks", "ref": "r", "status": "maybe"}]},
        "needs a ref": {**good, "claude_code": [{"surface": "hooks", "status": "ruled"}]},
        "unknown spike": {**good, "claude_code": [{"surface": "hooks", "ref": "r", "status": "spike", "spike": "S5"}]},
        "not in gaps.md": {**good, "claude_code": [{"surface": "hooks", "status": "open", "gap": "G-99"}]},
        "needs a reason": {**good, "claude_code": [{"surface": "hooks", "status": "na"}]},
    }
    for expected, row in bad_cases.items():
        errors = check({**base, "rows": [row]}, {"G-01"})
        assert any(expected in e for e in errors), (expected, errors)
    assert gap_ids_from("| G-01 | a |\ntext D-248 G29 and | x G-02 |\n") == {"G-01"}
    print("selftest: ok")


def main(argv: list[str]) -> int:
    if "--selftest" in argv:
        selftest()
        return 0
    data = yaml.safe_load((HERE / "grid.yaml").read_text(encoding="utf-8"))
    gap_ids = gap_ids_from((HERE / "gaps.md").read_text(encoding="utf-8"))
    errors = check(data, gap_ids)
    for e in errors:
        print(f"error: {e}")
    if errors:
        return 1
    by_status, by_surface, weak = summary(data)
    print(f"rows: {len(data['rows'])}")
    for h in data["hosts"]:
        print(f"{h}: " + ", ".join(f"{s} {by_status[h][s]}" for s in STATUSES))
        print("  surfaces: " + ", ".join(f"{s} {n}" for s, n in sorted(by_surface[h].items())))
    print("only open or na: " + (", ".join(r["id"] for r in weak) or "none"))
    unused = gap_ids - {c.get("gap") for r in data["rows"] for h in data["hosts"] for c in r[h]}
    if unused:
        print("note: gaps not used by any carrier: " + ", ".join(sorted(unused)))
    if "check" not in argv:
        (HERE / "grid.md").write_text(render(data, by_status, by_surface, weak), encoding="utf-8")
        print("wrote grid.md")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
