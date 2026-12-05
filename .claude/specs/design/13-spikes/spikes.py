"""Check the spike plan data and render plan.md and still-works.md.

A spike may hold cases: the folded probes of D-253 (E12) and its own parts. A case has its own pass,
fail and sources, and its effects count for its parent spike. The parent owns the evidence and the fallback.

Usage (from any folder):
    uv run -q --with pyyaml python3 spikes.py check       # check only
    uv run -q --with pyyaml python3 spikes.py render      # check, then render
    uv run -q --with pyyaml python3 spikes.py --selftest  # feed bad data, expect errors
Exit status is 1 on any error. Reported gaps (warnings) are not errors.
"""

import copy
import re
import sys
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
DATA = HERE / "spikes.yaml"
FAIL_CLASSES = {"returns-to-operator": 0, "amends-ruling": 0, "none-stated": 1, "ruled-fallback": 2}
FAIL_BASES = ("ruled", "reading")
UNPROVED_BASES = ("ruling", "default")
HOSTS = {"cc": "Claude Code", "oc": "OpenCode"}
SPIKE_IDS = [f"S{n}" for n in range(1, 29)]
NEEDED = ("title", "question", "pass", "preconditions", "results", "fail_class", "fail_cite", "fallback", "sources", "rig", "needs",
          "depends_on", "milestones")
CASE_NEEDED = ("id", "title", "pass", "fail", "sources")

SPIKE_REF = re.compile(r"(?<![\w-])S([1-9]|[12]\d)(?![\w-])")
# Ruling items such as "D-245, S8" or "D-245 (S1, M4)" reuse the letter S. Strip them before matching.
RULING_ITEMS = re.compile(r"D-\d+[ ,(]+(?:[A-Z]{1,2}\d+[a-z]?(?: clarified| follow-up(?: [a-z])?)?(?:, | and | to | )?)+")
# Also the D-245 item rows of SP1 8.4, such as "| S7 (b) |".
LOG_ITEMS = re.compile(r"\(S\d+,? (?:[a-z]\)|clarified|follow-up)|^\| S\d+ \([a-z]\)")
H4_ROW = re.compile(r"^\| S\d+ \|")
PUBLIC = [re.compile(p) for p in (r"(?<![\w.])/(?:Users|home|private|tmp|var)/", r"\b[A-Za-z]:\\", r"[\w.+-]+@[\w-]+\.[a-z]{2,}")]


# ---------------- scanning the sources ----------------

def strip_ruling_items(text: str) -> str:
    return LOG_ITEMS.sub("", RULING_ITEMS.sub("D-x", text))


def scan_lines(path: Path, log: bool) -> list[str]:
    lines = path.read_text(encoding="utf-8").splitlines()
    if not log:
        return [ln for ln in lines if not ln.startswith("spikes:")]  # the grid's own id list
    keep, in_precedence = [], False
    for ln in lines:
        if ln.startswith("## "):
            in_precedence = ln.startswith("## Precedence")
        if in_precedence or ln.startswith(("| D-24", "| D-25")):
            keep.append(ln)
    return keep


def scan(cfg: dict) -> tuple[dict, dict]:
    """Return {sid: {prefix: count}} for all citations, and the same for citations outside H.4 rows."""
    every, outside = {}, {}
    for src in cfg["scan"]:
        for ln in scan_lines(HERE / src["path"], src.get("log", False)):
            ids = {f"S{m}" for m in SPIKE_REF.findall(strip_ruling_items(ln))}
            for sid in ids:
                every.setdefault(sid, {}).setdefault(src["prefix"], 0)
                every[sid][src["prefix"]] += 1
                if not (src["prefix"] == "PD" and H4_ROW.match(ln)):
                    outside.setdefault(sid, {}).setdefault(src["prefix"], 0)
                    outside[sid][src["prefix"]] += 1
    return every, outside


# ---------------- checks ----------------

def items(cfg: dict) -> list[dict]:
    return [s for s in cfg["spikes"] if "removed" not in s]


def units(s: dict) -> list[tuple[str, dict]]:
    """The spike's own fail result and each case's fail result, with a label."""
    return [(s["id"], s["results"]["fail"])] + [(f"{s['id']}/{c['id']}", c["fail"]) for c in s.get("cases", [])]


def effects_of(cfg: dict, s: dict) -> dict:
    """The spike's fail effects merged with its cases' effects; per capability the worst wins."""
    out = {}
    for _, fail in units(s):
        for scope, caps in (fail.get("effects") or {}).items():
            for cap, eff in (caps or {}).items():
                old = out.get(scope, {}).get(cap)
                if old is None or cfg["severity"][eff] > cfg["severity"][old]:
                    out.setdefault(scope, {})[cap] = eff
    return out


def check_effects(where: str, effects: object, cfg: dict) -> list[str]:
    if not isinstance(effects, dict):
        return [f"{where}: effects is not a mapping"]
    errors = []
    for scope, caps in effects.items():
        allowed = cfg["capabilities"]["server" if scope == "server" else "host"]
        if scope not in ("cc", "oc", "server"):
            errors.append(f"{where}: unknown scope {scope!r}")
            continue
        for cap, eff in (caps or {}).items():
            if cap not in allowed:
                errors.append(f"{where}: unknown capability {scope}.{cap}")
            if eff not in cfg["effects"]:
                errors.append(f"{where}: unknown effect {eff!r}")
    return errors


def check_case(where: str, c: dict, cfg: dict) -> list[str]:
    errors = [f"{where}: a case misses {k}" for k in CASE_NEEDED if k not in c]
    if errors:
        return errors
    fail = c["fail"]
    if not fail.get("text") or not fail.get("cite") or fail.get("basis") not in FAIL_BASES:
        errors.append(f"{where}/{c['id']}: a case fail needs text, cite and basis ruled or reading")
    return errors + check_effects(f"{where}/{c['id']}", fail.get("effects", {}), cfg)


def check_item(s: dict, cfg: dict, ids: set) -> list[str]:
    where = s.get("id", "?")
    errors = [f"{where}: missing {k}" for k in NEEDED if k not in s]
    if errors:
        return errors
    if not str(s["pass"]).strip():
        errors.append(f"{where}: empty pass")
    if s["fail_class"] not in FAIL_CLASSES:
        errors.append(f"{where}: unknown fail_class {s['fail_class']!r}")
    if s["rig"] not in cfg["rigs"]:
        errors.append(f"{where}: unknown rig {s['rig']!r}")
    errors += [f"{where}: unknown also_rig {r}" for r in s.get("also_rigs", []) if r not in cfg["rigs"]]
    errors += [f"{where}: unknown dependency {d}" for d in s["depends_on"] if d not in ids]
    errors += [f"{where}: unknown milestone {m}" for m in s["milestones"] if m not in cfg["milestones"]]
    errors += [f"{where}: fallback rests on unknown {v}" for v in rests_on(s) if v not in ids]
    if not str(s["preconditions"]).strip():
        errors.append(f"{where}: empty preconditions")
    for c in s.get("cases", []):
        errors += check_case(where, c, cfg)
    needs = s["needs"]
    if not isinstance(needs, dict) or set(needs) != {"machine", "accounts", "paid_calls"} or not isinstance(needs.get("paid_calls"), str):
        errors.append(f"{where}: needs must hold machine, accounts and a quoted paid_calls")
    res = s["results"]
    for key in ("pass", "fail", "unproved"):
        if key not in res:
            errors.append(f"{where}: missing result {key}")
    if errors:
        return errors
    fail, unproved = res["fail"], res["unproved"]
    if not fail.get("text") or not fail.get("cite") or fail.get("basis") not in FAIL_BASES:
        errors.append(f"{where}: fail needs text, cite and basis ruled or reading")
    errors += check_effects(where, fail.get("effects", {}), cfg)
    if unproved.get("as") != "fail" or unproved.get("basis") not in UNPROVED_BASES:
        errors.append(f"{where}: unproved needs as: fail and basis ruling or default")
    if unproved.get("basis") == "ruling" and not unproved.get("cite"):
        errors.append(f"{where}: an unproved ruling needs a cite")
    for b in s.get("branches", []):
        if set(b) != {"when", "then", "cite"} or not all(isinstance(v, str) for v in b.values()):
            errors.append(f"{where}: a branch needs when, then and cite as text")
    return errors


def rests_on(s: dict, host: str | None = None) -> list[str]:
    """Spikes that a fallback rests on, for one host or for all hosts."""
    rest = s.get("fallback_rests_on", {})
    vals = [rest.get(host)] if host else list(rest.values())
    return [x for v in vals if v for x in (v if isinstance(v, list) else [v])]


def find_cycle(all_items: list[dict]) -> list[str]:
    deps = {s["id"]: s.get("depends_on", []) for s in all_items}
    state = {}

    def visit(n: str) -> bool:
        state[n] = 1
        for d in deps.get(n, []):
            if state.get(d) == 1 or (state.get(d) is None and visit(d)):
                return True
        state[n] = 2
        return False

    return [f"dependency cycle through {n}" for n in deps if state.get(n) is None and visit(n)]


def check_grid(cfg: dict) -> list[str]:
    """Each grid carrier with status spike is cited in that spike's sources, and each cited row has one."""
    path = next(HERE / s["path"] for s in cfg["scan"] if s["prefix"] == "grid")
    carriers = {}
    for row in yaml.safe_load(path.read_text(encoding="utf-8"))["rows"]:
        for host in ("claude_code", "opencode"):
            for c in row.get(host) or []:
                if c.get("status") == "spike":
                    for n in c["spike"] if isinstance(c["spike"], list) else [c["spike"]]:
                        carriers.setdefault(n, set()).add(row["id"])
    out = []
    for s in items(cfg):
        if not s["id"].startswith("S"):
            continue
        cited = {x.split()[1] for x in map(str, s["sources"]) if re.match(r"grid C-\d+$", x)}
        have = carriers.get(s["id"], set())
        out += [f"{s['id']}: grid {r} names this spike but is not in its sources" for r in sorted(have - cited)]
        out += [f"{s['id']}: source grid {r} has no carrier naming this spike" for r in sorted(cited - have)]
    return out


def check_milestones(cfg: dict) -> list[str]:
    """Report where an item's needed-by list and the milestones its failure stops differ."""
    out = []
    for s in items(cfg):
        if not effects_of(cfg, s) or s.get("milestone_note"):
            continue
        stopped = set(unreachable(cfg, combine(cfg, [s])))
        need = set(s["milestones"])
        if stopped != need:
            out.append(f"{s['id']}: needed by {sorted(need)}, but a fail stops {sorted(stopped)} (milestone map is a reading of H.2)")
    return out


def lint_public(name: str, text: str) -> list[str]:
    return [f"{name}: public-repo lint hit {m.group(0)!r}" for p in PUBLIC for m in p.finditer(text)]


def check(cfg: dict, every: dict, outside: dict) -> tuple[list[str], list[str]]:
    errors, warnings = [], []
    listed = [s["id"] for s in cfg["spikes"]]
    errors += [f"duplicate id {i}" for i in set(listed) if listed.count(i) > 1]
    errors += [f"{i} missing from spikes" for i in SPIKE_IDS if i not in listed]
    ids = {s["id"] for s in items(cfg)}
    for s in items(cfg):
        errors += check_item(s, cfg, ids)
    if errors:
        return errors, warnings
    errors += find_cycle(items(cfg))
    errors += [f"{sid} is cited in the sources but not in spikes.yaml" for sid in every if sid not in listed]
    for s in items(cfg):
        sid = s["id"]
        if s["fail_class"] == "none-stated":
            warnings.append(f"{sid}: no ruled fail outcome (none-stated)")
        if not str(s["fallback"]).strip():
            warnings.append(f"{sid}: empty fallback")
        if s.get("bar_open"):
            warnings.append(f"{sid}: pass bar to fix before the run - {s['bar_open']}")
        if s["results"]["fail"]["basis"] == "reading" and s["results"]["fail"].get("effects"):
            warnings.append(f"{sid}: fail effects are the writer's reading ({s['results']['fail']['cite']})")
        for c in s.get("cases", []):
            cid = f"{sid}/{c['id']}"
            if not str(c.get("fallback", "")).strip():
                warnings.append(f"{cid}: no ruled fail outcome (none-stated)")
            if c.get("bar_open"):
                warnings.append(f"{cid}: pass bar to fix before the run - {c['bar_open']}")
            if c["fail"]["basis"] == "reading" and c["fail"].get("effects"):
                warnings.append(f"{cid}: fail effects are the writer's reading ({c['fail']['cite']})")
        if sid not in every:
            errors.append(f"{sid}: never cited in the sources")
            continue
        if sid not in outside:
            warnings.append(f"{sid}: cited by id only in the H.4 table")
        for prefix in every[sid]:
            if not any(str(x).startswith(prefix) for x in s["sources"]):
                warnings.append(f"{sid}: cited in {prefix} files, but no {prefix} source is listed")
    for row in cfg.get("support", []):
        errors += [f"support {row['platform']} {row['item']}: unknown spike {x}" for x in row["spikes"] if x not in ids]
    warnings += check_grid(cfg) + check_milestones(cfg)
    errors += lint_public("spikes.yaml", DATA.read_text(encoding="utf-8")) if DATA.exists() else []
    return errors, warnings


# ---------------- effects, order and reachability ----------------

def worst(cfg: dict, s: dict) -> int:
    effs = [e for caps in effects_of(cfg, s).values() for e in (caps or {}).values()]
    return max((cfg["severity"][e] for e in effs), default=0)


def order(cfg: dict) -> list[dict]:
    """S22 first, then fail class, then worst effect, then id; never before a dependency."""
    def num(sid: str) -> int:
        return int(sid[1:])

    def key(s: dict) -> tuple:
        # returns-to-operator and amends-ruling first; the rest by the worst effect of a fail
        return (0 if s.get("first") else 1, min(FAIL_CLASSES[s["fail_class"]], 1), -worst(cfg, s), num(s["id"]))

    todo, done, out = sorted(items(cfg), key=key), set(), []
    while todo:
        nxt = next(s for s in todo if set(s["depends_on"]) <= done)
        todo.remove(nxt)
        done.add(nxt["id"])
        out.append(nxt)
    return out


def combine(cfg: dict, chosen: list[dict]) -> dict:
    """{(scope, cap): (effect, [ids])}: the worst effect wins; effects do not add."""
    out = {}
    for s in chosen:
        for scope, caps in effects_of(cfg, s).items():
            for cap, eff in (caps or {}).items():
                old = out.get((scope, cap))
                if old is None or cfg["severity"][eff] > cfg["severity"][old[0]]:
                    out[(scope, cap)] = (eff, [s["id"]])
                elif cfg["severity"][eff] == cfg["severity"][old[0]]:
                    label = old[0] if old[0] == eff else f"{old[0]} or {eff}"
                    out[(scope, cap)] = (label, old[1] + [s["id"]])
    return out


OPERATOR = {"returns-to-operator"}


def stops(emap: dict, scope: str, cap: str, kinds: set) -> bool:
    eff = emap.get((scope, cap), ("unaffected",))[0]
    return any(e in kinds for e in eff.split(" or "))


def unreachable(cfg: dict, emap: dict, kinds: set | None = None) -> list[str]:
    """Milestones that an effect of the given kinds stops (default: every blocking effect)."""
    kinds = set(cfg["blocking"]) if kinds is None else kinds
    out = []
    for name, need in cfg["milestones"].items():
        hit = any(stops(emap, h, c, kinds) for c in need.get("all_hosts", []) for h in HOSTS)
        hit |= any(all(stops(emap, h, c, kinds) for h in HOSTS) for c in need.get("any_host", []))
        hit |= any(stops(emap, "server", c, kinds) for c in need.get("server", []))
        if hit:
            out.append(name)
    return out


def keep_set(cfg: dict, host: str) -> list[str]:
    """Spikes that must pass, or whose proved fallback must hold, so that one host passes the H.2 Pilot row."""
    pilot = cfg["milestones"]["Pilot"]
    need = set()
    for s in items(cfg):
        effs = effects_of(cfg, s)
        bad = any(e != "unaffected" for c, e in (effs.get(host) or {}).items() if c in pilot.get("any_host", []))
        bad |= any(e != "unaffected" for c, e in (effs.get("server") or {}).items() if c in pilot.get("server", []))
        if bad or (s.get("pilot") and not effs):  # a quiet spike whose fallback the pilot must prove (S11)
            need.add(s["id"])
    for s in items(cfg):  # a needed or a quiet fallback that rests on another spike pulls that spike in
        if s["id"] in need or not effects_of(cfg, s):
            need.update(rests_on(s, host))
    return [s["id"] for s in order(cfg) if s["id"] in need]


# ---------------- rendering ----------------

def cell(caps: dict) -> str:
    return "; ".join(f"{c}: {e}" for c, e in (caps or {}).items()) or "-"


def render_case(c: dict) -> list[str]:
    fail = c["fail"]
    lines = [f"  - Case {c['id']}: {c['title']}" + (f" (was probe {c['was']})" if c.get("was") else ""),
             f"    - Pass: {c['pass']}"]
    if c.get("bar_open"):
        lines.append(f"    - Pass bar to fix before the run: {c['bar_open']}")
    lines.append(f"    - If it fails: {fail['text']} ({fail['cite']}; basis: {fail['basis']})")
    eff = "; ".join(f"{sc}.{cap}: {e}" for sc, caps in (fail.get("effects") or {}).items() for cap, e in (caps or {}).items())
    if eff:
        lines.append(f"    - Effects: {eff}")
    lines.append(f"    - Fallback: {c.get('fallback') or 'none ruled (see gaps.md)'}")
    if c.get("applies"):
        lines.append(f"    - Applies only when: {c['applies']}. Else not applicable (D-253 D7, D8)")
    lines.append(f"    - Sources: {', '.join(map(str, c['sources']))}" + (f". Notes: {c['notes']}" if c.get("notes") else ""))
    return lines


def render_item(s: dict, n: int, cfg: dict) -> list[str]:
    res, nd = s["results"], s["needs"]
    versions = list(dict.fromkeys(v for r in [s["rig"]] + s.get("also_rigs", []) for v in cfg["rigs"][r]["versions"]))
    lines = [f"### {n}. {s['id']} {s['title']}", "", f"- Question: {s['question']}", f"- Pass: {s['pass']}"]
    if s.get("bar_open"):
        lines.append(f"- Pass bar to fix before the run: {s['bar_open']}")
    lines += [f"- Preconditions: {s['preconditions']}",
              f"- If it passes: {res['pass']}",
              f"- If it fails: {res['fail']['text']} ({res['fail']['cite']}; basis: {res['fail']['basis']})",
              f"- Fail class: {s['fail_class']} ({s['fail_cite']})",
              f"- Fallback: {s['fallback'] or 'none ruled (see gaps.md)'}"]
    lines += [f"  - When {b['when'].rstrip('.')}: {b['then']} ({b['cite']})" for b in s.get("branches", [])]
    if res["fail"].get("conditional"):
        lines.append(f"- The fail effect applies only when: {res['fail']['conditional']}")
    if s.get("changes"):
        lines.append(f"- What changes on the fallback: {s['changes']}")
    if s.get("cases"):
        lines.append("- Cases (this spike owns their evidence and fallback, D-253 E12):")
        lines += [x for c in s["cases"] for x in render_case(c)]
    unp = res["unproved"]
    lines.append(f"- If unproved: counts as fail ({'by ruling: ' + unp['cite'] if unp['basis'] == 'ruling' else 'default, H.2 M0'})")
    rigs = ", ".join([s["rig"]] + s.get("also_rigs", []))
    lines += [f"- Rig: {rigs}. Machine: {', '.join(nd['machine'])}. Accounts: {', '.join(nd['accounts']) or 'none'}. Paid model calls: {nd['paid_calls']}",
              f"- Versions to record: {', '.join(versions)}",
              f"- Gates (the H.4 column names the milestone that uses the result): {s.get('gates', '-')}. "
              f"Needed by: {', '.join(s['milestones']) or 'none'} ({s.get('milestone_basis', '-')})"]
    if s.get("milestone_note"):
        lines.append(f"- Milestone note: {s['milestone_note']}")
    if s.get("pilot"):
        lines.append(f"- Pilot minimum: {s['pilot']}")
    lines += [
              f"- Depends on: {', '.join(s['depends_on']) or 'none'}. Sources: {', '.join(map(str, s['sources']))}"]
    if s.get("notes"):
        lines.append(f"- Notes: {s['notes']}")
    return lines + [""]


def render_plan(cfg: dict) -> str:
    seq = order(cfg)
    pos = {s["id"]: i + 1 for i, s in enumerate(seq)}
    out = ["# Spike plan (design step 4)", "", "Generated by `spikes.py render` from `spikes.yaml`. Do not edit by hand.", "",
           cfg["header"].rstrip(), "", "## Order", "",
           "| # | Id | Title | Rig | Fail class | Worst effect of a fail | Depends on |", "|---|---|---|---|---|---|---|"]
    for s in seq:
        w = worst(cfg, s)
        effs = {e for caps in s["results"]["fail"].get("effects", {}).values() for e in (caps or {}).values()}
        label = " or ".join(sorted(e for e in effs if cfg["severity"][e] == w)) or "unaffected"
        out.append(f"| {pos[s['id']]} | {s['id']} | {s['title']} | {s['rig']} | {s['fail_class']} | {label} | {', '.join(s['depends_on']) or '-'} |")
    removed = [s for s in cfg["spikes"] if "removed" in s]
    out += [""] + [f"{s['id']} is not in the plan: {s['removed']}" for s in removed] + [""]
    rig_order = []
    for s in seq:  # a rig that only hosts parts of other spikes still gets its section
        for r in [s["rig"]] + s.get("also_rigs", []):
            if r not in rig_order:
                rig_order.append(r)
    out += ["## Rigs", "", "A rig is one shared test setup. Rigs run in this order: " + ", ".join(rig_order) + ".", ""]
    for rid in rig_order:
        r = cfg["rigs"][rid]
        members = [s for s in seq if s["rig"] == rid]
        guests = [s["id"] for s in seq if rid in s.get("also_rigs", [])]
        out += [f"## {rid} {r['name']}", "", f"- Machine: {r['machine']}", f"- Who runs it: {r['runs']}", f"- Needs: {r['needs']}",
                f"- Accounts: {r['accounts']}",
                f"- Isolation: {r['isolation']}", f"- Evidence: {r['evidence']}", f"- Versions to record: {', '.join(r['versions'])}",
                f"- Members in order: {', '.join(s['id'] for s in members) or 'none'}" + (f". Also runs parts of: {', '.join(guests)}" if guests else ""), ""]
        for s in members:
            out += render_item(s, pos[s["id"]], cfg)
    return "\n".join(out).rstrip() + "\n"


def render_still(cfg: dict) -> str:
    seq = order(cfg)
    out = ["# What still works if a spike fails", "", "Generated by `spikes.py render` from `spikes.yaml`. Do not edit by hand.", "",
           "Fail means the worst ruled branch of the spike. Unproved counts as fail for every row (see `plan.md`).",
           "A case for a capability that the pilot does not claim is not applicable and has no effect (D-253 D7, D8).",
           "Effects do not add: per capability the worst one wins. Order: blocked and returns-to-operator, then quarantine, read-only, chat-approval-off, unaffected.",
           "A cell marked (reading) is the writer's reading, not a ruling. Rows with no effect are listed after the table.", "",
           "## Per spike (fail or unproved)", "",
           "Out of reach: a blocked, quarantine or read-only effect stops the milestone as ruled. Waits: a returns-to-operator effect holds it until the operator decides.",
           "The milestone map is the writer's reading of H.2 (see `spikes.yaml`).", "",
           "| Id | Claude Code | OpenCode | Server | Out of reach | Waits for the operator |", "|---|---|---|---|---|---|"]
    quiet = []
    for s in seq:
        if not effects_of(cfg, s):
            quiet.append(s)
            continue
        for label, fail in units(s):
            effs = fail.get("effects") or {}
            if not effs:
                continue
            mark = (" (reading)" if fail["basis"] == "reading" else "") + (" (conditional)" if fail.get("conditional") else "")
            one = combine(cfg, [{"id": label, "results": {"fail": fail}}])
            miss = ", ".join(unreachable(cfg, one, set(cfg["blocking"]) - OPERATOR)) or "-"
            wait = ", ".join(unreachable(cfg, one, OPERATOR)) or "-"
            out.append(f"| {label}{mark} | {cell(effs.get('cc'))} | {cell(effs.get('oc'))} | {cell(effs.get('server'))} | {miss} | {wait} |")
    out += ["", "A row marked (conditional) holds only under the condition stated in `plan.md`. A row such as S18/P-04 is a case of its spike.",
            "", "No effect on any capability (a ruled fallback or the LLD takes over):", ""]
    out += [f"- {s['id']}: {s.get('changes') or s['results']['fail']['text']}" for s in quiet]
    emap = combine(cfg, items(cfg))
    out += ["", "## Combined worst case: every spike and case fails", "", "Each cell shows the worst effect and the spikes that cause it.", "", "| Capability | Claude Code | OpenCode | Server |", "|---|---|---|---|"]
    for scope_group in ("host", "server"):
        for cap in cfg["capabilities"][scope_group]:
            scopes = HOSTS if scope_group == "host" else {"server": "Server"}
            hits = {sc: emap.get((sc, cap)) for sc in scopes}
            if not any(hits.values()):
                continue
            row = [f"{hits[k][0]} ({', '.join(hits[k][1])})" if hits.get(k) else ("-" if k in scopes else "") for k in ("cc", "oc", "server")]
            out.append(f"| {cap} | {row[0]} | {row[1]} | {row[2]} |")
    out += ["", f"Out of reach as ruled: {', '.join(unreachable(cfg, emap, set(cfg['blocking']) - OPERATOR)) or 'none'}. "
            f"Waits for the operator: {', '.join(unreachable(cfg, emap, OPERATOR)) or 'none'}.", "",
            "## Support matrix (per platform, runtime and host)", "", cfg["support_rule"].rstrip(), "",
            "| Platform | Runtime or host | Certified when these pass on it | Rig |", "|---|---|---|---|"]
    out += [f"| {r['platform']} | {r['item']} | {', '.join(r['spikes'])} | {r['rig']} |" for r in cfg.get("support", [])]
    out += ["", "## Pilot minimum per host (not Windows)", "", cfg["pilot_rule"].rstrip(), ""]
    notes = {s["id"]: s.get("pilot") for s in items(cfg)}
    for host, name in (("oc", "OpenCode (built first)"), ("cc", "Claude Code")):
        out.append(f"- {name}, one host version, one platform that is not Windows, one free runtime:")
        out += [f"  - {sid}: {notes[sid] or 'must pass'}" for sid in keep_set(cfg, host)]
    return "\n".join(out).rstrip() + "\n"


# ---------------- self-test ----------------

def selftest() -> int:
    assert strip_ruling_items("Separate tool (D-245, S8). x") == "Separate tool (D-x). x"
    cases = {"See 8.4 (D-245, S1, S2) and D-245 (S1, M1 to M5)": set(),
             "Changed by D-245 (S3 clarified)": set(), "spike S10 stays for the CLI (S3 a); (S8, follow-up a)": {"S10"},
             "D-252 (X1) names the spike of C8: S17": {"S17"}, "| S22 OpenCode per-session gate |": {"S22"},
             "PD H.4 S6: worktrees": {"S6"}, "| S7 (b) | The acceptance measures": set(), "D.3.2 S-21 and HT-OC-1": set()}
    for text, want in cases.items():
        got = {f"S{m}" for m in SPIKE_REF.findall(strip_ruling_items(text))}
        assert got == want, (text, got)
    cfg = yaml.safe_load(DATA.read_text(encoding="utf-8"))
    ids = {s["id"] for s in items(cfg)}
    good = next(s for s in items(cfg) if s["id"] == "S9")
    assert check_item(good, cfg, ids) == []
    bad_case = copy.deepcopy(next(s for s in items(cfg) if s.get("cases")))
    bad_case["cases"][0]["fail"]["effects"] = {"server": {"store": "broken"}}
    assert any("unknown effect" in e for e in check_item(bad_case, cfg, ids)), "case effect"
    bad_case["cases"][0].pop("sources")
    assert any("a case misses sources" in e for e in check_item(bad_case, cfg, ids)), "case sources"
    for mutate, needle in ((lambda s: s.pop("pass"), "missing pass"),
                           (lambda s: s.pop("preconditions"), "missing preconditions"),
                           (lambda s: s.update(preconditions=" "), "empty preconditions"),
                           (lambda s: s["results"]["fail"]["effects"].update(server={"store": "broken"}), "unknown effect"),
                           (lambda s: s["results"]["fail"]["effects"].update(cc={"nosuch": "blocked"}), "unknown capability"),
                           (lambda s: s.update(rig="R99"), "unknown rig"),
                           (lambda s: s.update(depends_on=["S99"]), "unknown dependency"),
                           (lambda s: s["results"]["unproved"].update(basis="ruling", cite=""), "needs a cite"),
                           (lambda s: s.update(fail_class="maybe"), "unknown fail_class")):
        bad = copy.deepcopy(good)
        mutate(bad)
        assert any(needle in e for e in check_item(bad, cfg, ids)), needle
    loop = [{"id": "A", "depends_on": ["B"]}, {"id": "B", "depends_on": ["A"]}]
    assert find_cycle(loop)
    two = [{"id": "X", "results": {"fail": {"effects": {"oc": {"claims": "read-only"}}}}},
           {"id": "Y", "results": {"fail": {"effects": {"oc": {"claims": "blocked"}}}}}]
    assert combine(cfg, two)[("oc", "claims")] == ("blocked", ["Y"])
    seq = [s["id"] for s in order(cfg)]
    assert seq[0] == "S22"
    assert all(seq.index(d) < seq.index(s["id"]) for s in items(cfg) for d in s["depends_on"])
    assert seq.index("S23") < seq.index("S26"), "D-253 E1"
    one = {"id": "Z", "results": {"fail": {"effects": {"server": {"store": "read-only"}}}},
           "cases": [{"id": "c", "fail": {"effects": {"server": {"store": "blocked"}}}}]}
    assert effects_of(cfg, one) == {"server": {"store": "blocked"}}

    def fake(sid: str, effects: dict, **more) -> dict:
        return {"id": sid, "depends_on": [], "fail_class": "ruled-fallback", "results": {"fail": {"effects": effects}}, **more}
    mini = {"milestones": {"Pilot": {"any_host": ["claims"], "server": ["store"]}}, "severity": cfg["severity"],
            "spikes": [fake("S1", {"oc": {"claims": "blocked"}}), fake("S2", {"cc": {"claims": "blocked"}}),
                       fake("S3", {}, fallback_rests_on={"oc": ["S5"]}), fake("S4", {"cc": {"upgrade": "blocked"}}),
                       fake("S5", {"server": {"web_approval": "blocked"}})]}
    assert keep_set(mini, "oc") == ["S1", "S5"] and keep_set(mini, "cc") == ["S2"], (keep_set(mini, "oc"), keep_set(mini, "cc"))
    fake_path, fake_mail = "/" + "Users/x/y", "a" + "@" + "b.co"
    assert len(lint_public("t", f"see {fake_path} and {fake_mail}")) == 2
    assert not lint_public("t", "see ../12-consumer/grid.yaml")
    print("selftest: ok")
    return 0


# ---------------- main ----------------

def main(argv: list[str]) -> int:
    mode = argv[1] if len(argv) > 1 else "check"
    if mode == "--selftest":
        return selftest()
    if mode not in ("check", "render"):
        print(__doc__)
        return 1
    cfg = yaml.safe_load(DATA.read_text(encoding="utf-8"))
    every, outside = scan(cfg)
    errors, warnings = check(cfg, every, outside)
    if errors:
        print("\n".join(f"ERROR {e}" for e in errors))
        return 1
    print("\n".join(f"GAP {w}" for w in warnings))
    n_s = len([s for s in items(cfg) if s["id"].startswith("S")])
    n_c = sum(len(s.get("cases", [])) for s in items(cfg))
    print(f"check: ok, {n_s} spikes, {n_c} cases, {len(warnings)} reported gaps")
    if mode == "render":
        outputs = {"plan.md": render_plan(cfg), "still-works.md": render_still(cfg)}
        lint = [e for name, text in outputs.items() for e in lint_public(name, text)]
        if lint:
            print("\n".join(f"ERROR {e}" for e in lint))
            return 1
        for name, text in outputs.items():
            (HERE / name).write_text(text, encoding="utf-8")
        print("render: wrote plan.md and still-works.md")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
