# /// script
# requires-python = ">=3.11"
# dependencies = ["pyyaml==6.0.2"]
# ///
"""Tamheed Agile Factory process definition tool (D-204).

process-definition.yaml is the source. This script renders the process model section 4 tables
from it and checks that the tables, the states and the rights agree.

  uv run procdef.py check           exit 1 on any error, print warnings
  uv run procdef.py selftest        prove the checker catches a broken definition
  uv run procdef.py render --write  rewrite the section 4 tables and the E.4 matrix
"""
import re
import sys
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
DEF = HERE / "process-definition.yaml"
TRANSITIONS = HERE.parent / "01-process-model" / "02-transitions.md"
ACCESS = HERE.parent / "06-product-design" / "03-agents-and-access.md"
INTERFACES = HERE.parent / "06-product-design" / "04-interfaces.md"

CODE_HEAD = ["| Code | Approval | Tag |", "|---|---|---|"]
MOVE_HEAD = ["| From | To | Who | Server rule | Approval | Tag |", "|---|---|---|---|---|---|"]
CREATE = "(create)"


def load():
    return yaml.safe_load(DEF.read_text())


SAME = "the same"


def actor_of(who, roles=()):
    """The actor code or role that a Who entry starts with; the rest is a qualifier."""
    return next((r for r in sorted(roles, key=len, reverse=True) if who.startswith(r)), who.split(" ", 1)[0])


def state_values(token, t):
    """State names a From or To token stands for. Handles notes in brackets and second axes like Risk State."""
    base = re.sub(r" \(.*\)$", "", token)
    for axis in t.get("axes", []):
        if base.startswith(axis["name"] + " "):
            rest = base[len(axis["name"]) + 1:]
            return axis["values"] if rest == "any" else rest.split(" or ")
    return [base]


def move_row(m):
    to = m["to"] + (f" ({m['to_note']})" if m.get("to_note") else "")
    cols = [", ".join(m["from"]), to, ", ".join(m["who"]), m["rule"], m["approval"], m["tags"]]
    return "| " + " | ".join(cols) + " |"


def render_tables(d):
    """Map a heading line (or the code-table key) to the table lines it owns."""
    out = {"codes": CODE_HEAD + [f"| {', '.join(c['codes'])} | {c['meaning']} | {c['tags']} |" for c in d["approval_codes"]]}
    for t in d["types"]:
        out[f"#### {t['section']} {t['name']}"] = MOVE_HEAD + [move_row(m) for m in t["moves"]]
    return out


def table_spans(lines):
    """Find the code table and each type table in 02-transitions.md: key -> (start, end)."""
    spans, i = {}, 0
    while i < len(lines):
        key = "codes" if lines[i] == CODE_HEAD[0] else (lines[i] if lines[i].startswith("#### 4.") else None)
        if key:
            s = i if key == "codes" else i + 1
            e = s
            while e < len(lines) and lines[e].startswith("|"):
                e += 1
            spans[key] = (s, e)
            i = e
        else:
            i += 1
    return spans


def render(write):
    d, lines = load(), TRANSITIONS.read_text().splitlines()
    want, spans, errors = render_tables(d), table_spans(lines), []
    for key in want.keys() - spans.keys():
        errors.append(f"table missing in 02-transitions.md: {key}")
    for key in spans.keys() - want.keys():
        errors.append(f"table in 02-transitions.md has no definition: {key}")
    for key, (s, e) in sorted(spans.items(), key=lambda kv: -kv[1][0]):
        if key in want and lines[s:e] != want[key]:
            errors.append(f"table differs from the definition: {key}")
            lines[s:e] = want[key]
    if write and errors:
        TRANSITIONS.write_text("\n".join(lines) + "\n")
    return errors


def semantic(d):
    errors, warnings = [], []
    actors, roles = set(d["actors"]), d.get("roles", [])
    codes = {c for row in d["approval_codes"] for c in row["codes"]}
    outside = {c for row in d["approval_codes"] if row.get("used_outside_section_4") for c in row["codes"]}
    used = set()
    for t in d["types"]:
        names = {s["name"] for s in t["states"]}
        axis_values = {v for a in t.get("axes", []) for v in a["values"]}
        if not names:
            errors.append(f"{t['name']}: no states declared")
            continue
        reached, exits = set(), set()
        for m in t["moves"]:
            where = f"{t['section']} {t['name']}: {', '.join(m['from'])} -> {m['to']}"
            on_axis = any(state_values(s, t) != [re.sub(r" \(.*\)$", "", s)] for s in m["from"])
            for s in m["from"]:
                for v in state_values(s, t) if s != CREATE else []:
                    if v not in names | axis_values:
                        errors.append(f"{where}: state '{v}' is not declared")
            if m["to"] != SAME and m["to"] not in (axis_values if on_axis else names):
                errors.append(f"{where}: state '{m['to']}' is not declared")
            for w in m["who"]:
                if actor_of(w, roles) not in actors | set(roles):
                    errors.append(f"{where}: actor '{actor_of(w, roles)}' is not in the roster")
            found = set(re.findall(r"AP-[A-Z]+", m["approval"]))
            for c in found - codes:
                errors.append(f"{where}: approval code {c} is not defined")
            used |= found
            if not on_axis:
                reached.add(m["to"])
                exits |= {re.sub(r" \(.*\)$", "", s) for s in m["from"] if s != CREATE}
        for s in t["states"]:
            if s["name"] not in reached:
                warnings.append(f"{t['name']}: state {s['name']} is never entered by a move")
            if s["category"] != "C" and s["name"] not in exits:
                warnings.append(f"{t['name']}: state {s['name']} has no move out")
    for c in sorted(codes - used - outside):
        errors.append(f"approval code {c} is not used by any section 4 move and is not marked used_outside_section_4")
    return errors, warnings



def qualifier(who):
    m = re.search(r"\((.+)\)$", who)
    return m.group(1) if m else None


def e4_cells(d, kind):
    """Generated E.4 cells for one derived row: actor -> cell text."""
    roles, cells = d.get("roles", []), {}
    if kind == "create":
        per = {}
        for t in d["types"]:
            for m in t["moves"]:
                if m["from"] == [CREATE]:
                    for w in m["who"]:
                        q, a = qualifier(w), actor_of(w, roles)
                        for member in d.get("role_members", {}).get(a, [a]):
                            per.setdefault(member, {}).setdefault(t["name"], set()).add(q)
        everyone = {name for a, ts in per.items() if a != "SV" for name in ts}
        for a, ts in per.items():
            full = set(ts) == everyone
            items = [n if None in qs else f"{n} ({', '.join(sorted(qs))})" for n, qs in sorted(ts.items())]
            cells[a] = "Y" if full else ", ".join(items)
        for a, extra in d["access_matrix"].get("extra", {}).get("Create items", {}).items():
            cells[a] = extra if cells.get(a, "-") == "-" else f"{cells[a]}, {extra}"
    else:
        per = {}
        for t in d["types"]:
            for m in t["moves"]:
                if m["approval"] != "no":
                    for w in m["who"]:
                        to = m["to"] + (f" ({m['to_note']})" if m.get("to_note") else "")
                        per.setdefault(actor_of(w, roles), {}).setdefault(m["approval"], {})[f"{t['name']} to {to}"] = None
        for a, groups in per.items():
            cells[a] = "Y" if a == "OP" else "A: " + "; ".join(f"{', '.join(v)} ({k})" for k, v in groups.items())
    return cells


def render_e4(d):
    am = d["access_matrix"]
    cols = am["columns"]
    out = ["| Right | " + " | ".join(cols) + " |", "|" + "---|" * (len(cols) + 1)]
    for r in am["rows"]:
        cells = e4_cells(d, r["derived"]) if r.get("derived") else r["cells"]
        out.append(f"| {r['right']} | " + " | ".join(cells.get(c, "-") for c in cols) + " |")
    return out


def check_e4(d, write):
    lines = ACCESS.read_text().splitlines()
    s = next(i for i, l in enumerate(lines) if l.startswith("| Right |"))
    e = s
    while e < len(lines) and lines[e].startswith("|"):
        e += 1
    want = render_e4(d)
    if lines[s:e] == want:
        return []
    if write:
        lines[s:e] = want
        ACCESS.write_text("\n".join(lines) + "\n")
    return ["E.4 summary matrix differs from the definition"]




def members(d, who):
    """Actor codes a Who entry stands for. A role maps to its listed members."""
    a = actor_of(who, d.get("roles", []))
    return d.get("role_members", {}).get(a, [a])


def kind_paths(d):
    """Per kind: from a create move, every reached open state has a way out, and some Closed state is reached."""
    errors = []
    for t in d["types"]:
        cat = {s["name"]: s["category"] for s in t["states"]}
        for kind in t.get("kinds") or [None]:
            moves = [m for m in t["moves"] if kind is None or kind in m.get("only_kinds", [kind])]
            if t.get("axes"):
                moves = [m for m in moves if all(state_values(f, t) == [re.sub(r" \(.*\)$", "", f)] for f in m["from"])]
            outs = {}
            for m in moves:
                for f in m["from"]:
                    outs.setdefault(re.sub(r" \(.*\)$", "", f), set()).add(m["to"])
            seen, todo = set(), list(outs.get(CREATE, []))
            while todo:
                s = todo.pop()
                if s in seen or s == SAME:
                    continue
                seen.add(s)
                todo += list(outs.get(s, []))
            label = t["name"] + (f" (kind {kind})" if kind else "")
            for s in sorted(seen):
                if cat.get(s) != "C" and not outs.get(s, set()) - {s}:
                    errors.append(f"{label}: state {s} is reached but has no move out")
            if not any(cat.get(s) == "C" for s in seen):
                errors.append(f"{label}: no Closed state is reachable from create")
    return errors


def check_basis(d):
    """E.4 rows that name their basis moves must give a right to exactly the actors of those moves."""
    errors, index = [], {}
    for t in d["types"]:
        for m in t["moves"]:
            index.setdefault(f"{t['name']}: {', '.join(m['from'])} -> {m['to']}", []).append(m)
    for r in d["access_matrix"]["rows"]:
        if "basis" not in r:
            continue
        derived = set()
        for b in r["basis"]:
            if b not in index:
                errors.append(f"E.4 '{r['right']}': basis move not found: {b}")
                continue
            for m in index[b]:
                derived |= {a for w in m["who"] for a in members(d, w)}
        held = {a for a, v in r["cells"].items() if v != "-"}
        if derived != held:
            errors.append(f"E.4 '{r['right']}': cells allow {sorted(held)}, the basis moves allow {sorted(derived)}")
    return errors


def engine_tools(d, write):
    """Render the Who column of F.2.8 and compare each tool with the E.4 row it serves (sub-agents only)."""
    errors, lines = [], INTERFACES.read_text().splitlines()
    start = next(i for i, l in enumerate(lines) if l.startswith("### F.2.8"))
    subs = set(d["role_members"]["any sub-agent"])
    rows = {r["right"]: r for r in d["access_matrix"]["rows"]}
    by_tools, found = {e["tools"]: e for e in d["engine_tools"]}, set()
    for i in range(start + 1, len(lines)):
        if lines[i].startswith("#"):
            break
        # A tool row need not start with a code name: D-237 tools have no name yet (D-240).
        if not lines[i].startswith("|") or lines[i].startswith(("| Tool", "|---")):
            continue
        c = lines[i].strip().strip("|").split("|")
        e = by_tools.get(c[0].strip())
        if not e:
            errors.append(f"F.2.8 tool row has no definition: {c[0].strip()}")
            continue
        found.add(e["tools"])
        want = " " + ", ".join(e["who"]) + " "
        if c[1] != want:
            errors.append(f"F.2.8 Who column differs from the definition: {e['tools']}")
            c[1] = want
            lines[i] = "|" + "|".join(c) + "|"
    for t in by_tools.keys() - found:
        errors.append(f"F.2.8 has no row for defined tools: {t}")
    for e in d["engine_tools"]:
        if "e4" not in e:
            continue
        cells = rows[e["e4"]["row"]]["cells"]
        keep = lambda v: v != "-" and (v == "P" if e["e4"].get("only") == "P" else v != e["e4"].get("not"))
        held = {a for a, v in cells.items() if a in subs and keep(v)}
        who = {actor_of(w) for w in e["who"]} & subs
        if held != who:
            errors.append(f"F.2.8 {e['tools']}: Who gives {sorted(who)}, E.4 '{e['e4']['row']}' gives {sorted(held)}")
    if write:
        INTERFACES.write_text("\n".join(lines) + "\n")
    return errors


def selftest():
    """The checker must catch a broken definition: undeclared state, unknown actor, undefined code."""
    d = load()
    epic = next(t for t in d["types"] if t["name"] == "Epic")
    epic["moves"].append({"from": ["Nowhere"], "to": "Closed", "who": ["XX"], "rule": "", "approval": "AP-NOPE", "tags": ""})
    errors, _ = semantic(d)
    text = "\n".join(errors)
    assert "state 'Nowhere' is not declared" in text, text
    assert "actor 'XX' is not in the roster" in text, text
    assert "approval code AP-NOPE is not defined" in text, text
    assert semantic(load())[0] == [], "the real definition must be clean"
    d = load()
    epic = next(t for t in d["types"] if t["name"] == "Epic")
    epic["states"].append({"name": "Limbo", "category": "P"})
    epic["moves"].append({"from": ["New"], "to": "Limbo", "who": ["PL"], "rule": "", "approval": "no", "tags": ""})
    assert any("state Limbo is reached but has no move out" in e for e in kind_paths(d)), "kind_paths missed a dead end"
    row = next(r for r in d["access_matrix"]["rows"] if r["right"] == "Verified state")
    row["cells"]["CU"] = "Y"
    assert any("'Verified state'" in e for e in check_basis(d)), "check_basis missed a wrong cell"
    assert kind_paths(load()) == [] and check_basis(load()) == [], "the real definition must pass both"
    print("selftest passed")
    return 0


def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else "check"
    if cmd == "selftest":
        return selftest()
    d = load()
    if cmd == "render":
        write = "--write" in sys.argv
        errors = render(write) + check_e4(d, write) + engine_tools(d, write)
        print("\n".join(errors) or "tables match the definition")
        return 0
    errors = render(False) + check_e4(d, False) + engine_tools(d, False) + kind_paths(d) + check_basis(d)
    sem_err, warnings = semantic(d)
    errors += sem_err
    for w in warnings:
        print("warning:", w)
    for e in errors:
        print("error:", e)
    print(f"\n{len(errors)} errors, {len(warnings)} warnings")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
