# /// script
# requires-python = ">=3.11"
# dependencies = ["pyyaml==6.0.2"]
# ///
"""Run the hand-written gate examples (D-218) against small reference predicates.

Each check has the current rule and the rule before its fix (D-183, D-231). Every
example must match "then" under the current rule and "old" under the old rule.
process-definition.yaml is read only to confirm names and to look up move actors.
It never supplies an expected value. This file does not import procdef.py.
Usage: uv run examples.py (it also replaces each rule by constant answers and expects failures)
"""
import re
import sys
from pathlib import Path

import yaml

HERE = Path(__file__).parent
EXAMPLES = HERE / "examples" / "gate-examples.yaml"
DEFINITION = HERE / "process-definition.yaml"
LINKS_DOC = HERE.parent / "01-process-model" / "03-links.md"

DECISION_LINKS = {"Implements", "Derives From", "Decided By"}
CR_TARGET_LINKS = {"Adds", "Modifies", "Removes"}
EVIDENCE_OK = {"Met", "Pass"}


# --- shared helpers -------------------------------------------------------------
def linked(g, sources, kinds):
    return {t for s, k, t in g["links"] if s in sources and k in kinds}


def disposition(item):
    return item.get("disposition") if item and item["state"] == "Closed" else None


def current_evidence(g, ev):
    """PM §7.3: the latest live result for the current revision is Met or Pass."""
    rev = g["items"][ev].get("revision")
    live = [r for r in g.get("results", []) if r["of"] == ev and r["revision"] == rev and not r.get("retracted")]
    # shortcut: list order stands for result order (§7.3 ancestry). Pins of Shared Steps,
    # command and image are not modelled. Upgrade when the engine's evidence reader exists.
    return bool(live) and live[-1]["outcome"] in EVIDENCE_OK


# --- reference predicates: (current, old) -----------------------------------------
def decisions_approved(g):
    pop = linked(g, set(g["scope"]), DECISION_LINKS)
    return "fail" if any(g["items"][d]["state"] not in ("Approved", "Implemented") for d in pop) else "pass"


def decisions_approved_old(g):
    pop = linked(g, set(g["scope"]), DECISION_LINKS)
    return "fail" if any(g["items"][d]["state"] == "Proposed" for d in pop) else "pass"


def risk_population(g):
    """PM §8: Risks that an item in scope links to by Related (either direction) or Mitigates."""
    scope = set(g["scope"])
    targets = {t for s, k, t in g["links"] if s in scope and k in ("Related", "Mitigates")}
    targets |= {s for s, k, t in g["links"] if t in scope and k == "Related"}
    return [r for r in targets if g["items"][r]["type"] == "Risk" and g["items"][r]["state"] == "Active"
            and g["items"][r]["risk_state"] in ("Open", "Materialized")]


def dischargers(g, risk):
    return {s for s, k, t in g["links"] if k == "Discharges" and t == risk}


def discharges_now(g, ev):
    if g["items"][ev]["type"] == "Acceptance Criterion":
        return criterion_met(g, ev)
    return current_evidence(g, ev)


def risks_discharged(g):
    ok = all(any(discharges_now(g, e) for e in dischargers(g, r)) for r in risk_population(g))
    return "pass" if ok else "fail"


def risks_discharged_old(g):
    return "pass" if all(dischargers(g, r) for r in risk_population(g)) else "fail"


def cr_merge(g):
    applied = all(e.get("applied") for e in g["change_set"])  # each entry's apply event (§3.18)
    return "allowed" if applied else "refused"


def cr_merge_old(g):
    return "allowed" if any(t["revisions_since_approval"] > 0 for t in g["targets"].values()) else "refused"


def crs_on_scope(g):
    scope = set(g["scope"])
    reach = scope | {s for s, k, t in g["links"] if k == "Tests" and t in scope}
    return [s for s, k, t in g["links"] if k in CR_TARGET_LINKS and t in reach]


def rel_crs_merged(g):
    items = g["items"]
    for cr in crs_on_scope(g):
        it = items[cr]
        if it["state"] == "Approved":
            return "fail"
        partly_revoked = disposition(it) == "Revoked" and it.get("applied_entries", 0) > 0
        merged_fix = any(c.get("compensates") == cr and disposition(c) == "Merged" for c in items.values())
        if partly_revoked and not merged_fix:
            return "fail"
    return "pass"


def rel_crs_merged_before_d183(g):
    items = g["items"]
    bad = [cr for cr in crs_on_scope(g) if disposition(items[cr]) not in ("Merged", "Revoked")]
    return "fail" if bad else "pass"


def rel_crs_merged_before_d231(g):
    return "fail" if any(g["items"][cr]["state"] == "Approved" for cr in crs_on_scope(g)) else "pass"


def restore_start(g):
    start = max(r["to"] for r in g["reservations"] if r["offsite"]) + 1
    return "reuse" if any(i >= start for i in g["shown"]) else "safe"


def restore_start_old(g):
    start = g["backup_counter"] + 1
    return "reuse" if any(i >= start for i in g["shown"]) else "safe"


def show_id(g):
    ok = any(r["offsite"] and r["from"] <= g["id"] <= r["to"] for r in g["reservations"])
    return "allowed" if ok else "refused"


def show_id_old(g):
    return "allowed" if any(r["from"] <= g["id"] <= r["to"] for r in g["reservations"]) else "refused"


def replay_old(g):
    return {"fact": "applied", "state": "inbox"}.get(g["record"], "refused")


def replay(g):
    if g["record"] not in ("fact", "state"):
        return "refused"
    return "inbox" if g["record_epoch"] < g["server_epoch"] else replay_old(g)


def tested_by(g, target):
    return [s for s, k, t in g["links"] if k == "Tests" and t == target]


def in_scope(g):
    """An Epic's or Feature's subtree, or a release's scope list (PM §8)."""
    return set(g["scope"]) | descendants(g, g["scope"])


def live_criteria(g):
    items = g["items"]
    return [a for i in in_scope(g) for a in tested_by(g, i)
            if items[a]["type"] == "Acceptance Criterion" and items[a]["state"] != "Closed"]


def empty_reading(g):
    """D-233: with no requirement story in scope, an empty criteria check reads not applicable."""
    has_req = any(g["items"][i]["type"] == "User Story" and g["items"][i].get("kind") in REQUIREMENT_KINDS
                  for i in in_scope(g))
    return "indeterminate" if has_req else "not applicable"


def acs_met(g):
    """PM §8 acs-met, §7.3: the latest counting verdict of each live criterion is Met with current evidence.
    A coverage check: empty reads indeterminate (D-135), or not applicable without a requirement story (D-233)."""
    pop = live_criteria(g)
    if not pop:
        return empty_reading(g)
    return "pass" if all(criterion_met(g, a) for a in pop) else "fail"


def latest_verdict(g, a):
    """PM §7.3: the latest live verdict by the Verifier or the operator. Agent-reported ones never count."""
    counted = [v for v in g.get("verdicts", []) if v["of"] == a and v["writer"] in ("VE", "OP")
               and not v.get("retracted")]
    return counted[-1] if counted else None


def criterion_met(g, a):
    """PM §7.3: the latest live Verifier or operator verdict is Met, and its evidence is current."""
    v = latest_verdict(g, a)
    if not v or v["outcome"] != "Met":
        return False
    if v["evidence"] == "inspection":
        return v["criterion_revision"] == g["items"][a]["revision"]
    return v["evidence"] in tested_by(g, a) and current_evidence(g, v["evidence"])


def rule_t(g):
    cases = [c for i in g["scope"] for c in tested_by(g, i) if g["items"][c]["type"] == "Test Case"]
    if not cases:
        return "indeterminate"
    return "pass" if all(current_evidence(g, c) for c in cases) else "fail"


def descendants(g, roots):
    found, todo = set(), list(roots)
    while todo:
        parent = todo.pop()
        kids = {t for s, k, t in g["links"] if k == "Child" and s == parent} - found
        found |= kids
        todo += kids
    return found


def wbs_done(g):
    open_ = [d for d in descendants(g, g["scope"]) if g["items"][d]["state"] not in ("Closed", "Deferred")]
    return "fail" if open_ else "pass"


def defects_closed(g):
    items, scope = g["items"], set(g["scope"])
    bugs = {t for s, k, t in g["links"] if k == "Child" and s in scope and items[t]["type"] == "Bug"}
    bugs |= {k for k, it in items.items() if it["type"] == "Production Bug" and it.get("found_in") in scope}
    bad = [b for b in bugs if items[b]["severity"] in (1, 2) and items[b]["state"] != "Closed"]
    return "fail" if bad else "pass"


GATE_BLOCKS = {"Ready": "Active", "Done": "Resolved", "Checkpoint": "Resolved", "Approval": "Closed"}


def execution_gate(g):
    items = g["items"]
    gates = [s for s, k, t in g["links"] if k == "Gates" and t in g["scope"]]
    bad = [x for x in gates if items[x]["state"] == "Active" and GATE_BLOCKS[items[x]["gate_kind"]] == g["move_to"]
           and items[x]["outcomes"][-1] != "Go"]
    return "fail" if bad else "pass"


# --- structural gates (PM §8 G-*) -----------------------------------------------
def g_ids(g):
    """Every endpoint of a link, item-reference field and record exists. Reads legacy-settled items too."""
    known = set(g["items"]) | set(g.get("stakeholders", []))
    ends = [e for s, _, t in g["links"] for e in (s, t)]
    ends += [e for s, _, t in g.get("refs", []) for e in (s, t)]
    ends += [r["of"] for r in g.get("verdicts", []) + g.get("results", [])]
    return "fail" if any(e not in known for e in ends) else "pass"


WORK = {"Epic", "Feature", "User Story", "Task", "Bug", "Production Bug"}
# shortcut: only the §5 rows that the G-REL examples use, written by hand from 03-links.md.
# Cardinality and the "Bug of Feature only at Cause Integration" condition are not modelled.
ENDPOINTS = {
    "Tests": {"Acceptance Criterion": {"User Story[Requirement]", "User Story[Non-functional]", "Constraint", "Feature"},
              "Test Case": {"Task", "Bug", "Production Bug", "User Story", "Constraint", "Decision", "Risk",
                            "Issue[Question]", "Spike", "Acceptance Criterion"}},
    "Child": {"Epic": {"Feature"}, "Feature": {"User Story", "Spike", "Bug"}, "User Story": {"Bug", "Task"},
              "Bug": {"Task"}, "Production Bug": {"Task"}, "Spike": {"Task"}},
    "Implements": {w: {"Decision", "Constraint", "User Story[Requirement]", "User Story[Non-functional]",
                       "Issue[Question]", "Acceptance Criterion"} for w in WORK},
}


def g_rel(g):
    def names(it):
        return {it["type"], f"{it['type']}[{it.get('kind')}]"}
    for s, k, t in g["links"]:
        allowed = ENDPOINTS[k].get(g["items"][s]["type"], set())
        if not names(g["items"][t]) & allowed:
            return "fail"
    return "pass"


DECISION_STATES = {"Draft", "Proposed", "Deferred", "Approved", "Implemented", "Closed"}  # PM §3.15


def g_dec_status(g):
    decs = [it for it in g["items"].values() if it["type"] == "Decision"]
    bad = [d for d in decs if d["state"] not in DECISION_STATES or (d["tier"] == "Decision" and d["state"] == "Draft")]
    return "fail" if bad else "pass"


REQUIREMENT_KINDS = {"Requirement", "Non-functional"}


def g_req_src(g):
    s = g["items"][g["story"]]
    return "fail" if not s.get("source_kind") or not str(s.get("source_span") or "").strip() else "pass"


def g_trace(g):
    """One live MVP requirement story. Any other story reads not applicable (D-232)."""
    sid, items = g["story"], g["items"]
    s = items[sid]
    if s.get("kind") not in REQUIREMENT_KINDS or not s.get("mvp"):
        return "not applicable"
    parent = any(k == "Child" and t == sid and items[p]["type"] == "Feature" for p, k, t in g["links"])
    ready_ac = any(items[a]["type"] == "Acceptance Criterion" and items[a]["state"] == "Ready" for a in tested_by(g, sid))
    decision_leg = bool(linked(g, {sid}, DECISION_LINKS))
    return "pass" if parent and ready_ac and decision_leg else "fail"


def g_complete(g):
    it = g["items"][g["item"]]

    def live_question(q):
        target = g["items"].get(q)
        return bool(target) and target["type"] == "Issue" and target.get("kind") == "Question" and target["state"] != "Closed"
    if it.get("placeholders", 0) or not all(live_question(q) for q in it.get("markers", [])):
        return "fail"
    return "pass"


# --- release checks (PM §6.6) ----------------------------------------------------
DELIVERED = {"Completed", "Accepted with deviation"}  # shortcut: story dispositions only; add others per type


def rel_scope_verified(g):
    items = g["items"]
    if not g["scope"]:
        return "indeterminate"
    bad = [i for i in g["scope"] if disposition(items[i]) not in DELIVERED or items[i].get("regressed")]
    return "fail" if bad else "pass"


def rel_acs_met(g):
    if g["release"]["kind"] in ("Hotfix", "Patch"):
        return "not applicable"
    splits = g.get("splits", [])
    if any(s not in g["scope"] for sp in splits for s in sp["stories"]):
        return "fail"
    pop = set(live_criteria(g)) | {sp["criterion"] for sp in splits}
    if not pop:
        return empty_reading(g)
    # §6.5: the end-to-end verdict binds to the candidate manifest, so one for an older candidate does not count.
    bound = all((latest_verdict(g, sp["criterion"]) or {}).get("manifest") == g.get("manifest") for sp in splits)
    return "pass" if bound and all(criterion_met(g, a) for a in pop) else "fail"


def rel_combined_e2e(g):
    trusted = [r for r in g.get("runs", []) if r["trusted"]]
    ok = bool(trusted) and trusted[-1]["manifest"] == g["manifest"] and trusted[-1]["outcome"] == "Pass"
    return "pass" if ok else "fail"


def rel_regression_passed(g):
    items = g["items"]
    # shortcut: every case in the project is in an Area Path in scope. List order stands for run order.
    suite = [c for c, it in items.items() if it["type"] == "Test Case" and it["state"] == "Ready" and it.get("regression")]
    if not any(items[c].get("test_type") == "e2e" for c in suite):
        return "fail"
    for c in suite:
        on_ref = [r for r in g.get("results", []) if r["of"] == c and r["ref"] == g["release_ref"]]
        if not on_ref or on_ref[-1]["outcome"] != "Pass":
            return "fail"
    return "pass"


def rel_sprints_closed(g):
    if g["release"]["kind"] != "Release":
        return "not applicable"  # D-232: outside the check's scope
    return "fail" if any(s not in ("Closed", "Cancelled") for s in g.get("sprints", {}).values()) else "pass"


def rel_production_bugs(g):
    bad = [it for it in g["items"].values() if it["type"] == "Production Bug" and it["severity"] in (1, 2)
           and it["state"] != "Closed"]
    return "fail" if bad else "pass"


def rel_untracked(g):
    bad = [c for c in g["commits"] if not c.get("item") and not c.get("chore") and not c.get("bot")]
    return "fail" if bad else "pass"


def rel_unverified_merge(g):
    bad = [c for c in g["commits"] if c.get("unverified") and not c.get("checked") and not c.get("accepted")]
    return "fail" if bad else "pass"


def rel_hotfix_merged(g):
    bad = [h for h in g["hotfixes"] if h["after_branch_point"] and h["tag_commit"] not in g["ref_ancestors"]]
    return "fail" if bad else "pass"


def rel_scope_in_tag(g):
    bad = [i for i in g["scope"] if g["items"][i]["merge_commit"] not in g["ref_ancestors"]]
    return "fail" if bad else "pass"


# --- promotion and restore (PM §6.5, §9.2; D-234, D-235) ---------------------------
def promotion_row(g):
    """One repo row, from what the mirror observes. A connector report is never read."""
    if not g["observable"]:
        return "Unknown"
    if g.get("tag") and g["tag"] != g["tested"]:
        return "Tag elsewhere"  # D-236: the unapproved-tag path (D-209)
    on_main = g["main"] == g["tested"] or g.get("main_after_tested", False)
    if on_main:
        return "Tagged" if g.get("tag") else "Main advanced"  # D-236: Tagged needs main at the tested commit
    return "Waiting" if g["main"] == g["expected_head"] else "Diverged"  # D-236: a tag before the fast-forward waits


def release_promotion(g):
    rows = g["rows"]
    if "Tag elsewhere" in rows:
        return "Unapproved tag"  # D-236, D-209
    if all(r == "Tagged" for r in rows):
        return "Shipped"
    if "Tagged" in rows and ("Diverged" in rows or g.get("go_void_or_cancelled")):
        return "Partially promoted"  # D-235, D-236
    if "Diverged" in rows:
        return "Go void"
    return "In progress"


def restore_pick(g):
    ok = [m["id"] for m in g["manifests"] if m["complete"] and m["verifies"]]  # listed oldest first
    return ok[-1] if ok else "none"


def tag_after_restore(g):
    if g["go_valid"]:
        return "counts"
    if g["on_tested_commit"] and g["go_pending_at_backup"]:
        return "Go lost in restore"
    return "unapproved tag"


# --- rules that cut across checks (PM §8, §6.6) -------------------------------------
NEVER_WAIVED = {"rel-combined-e2e", "rel-unverified-merge"}
READS_LEGACY = {"G-IDS", "G-REL"}
NO_POPULATION = {"change-request-merge", "restore-start", "show-id", "replay", "promotion-row",
                 "release-promotion", "restore-pick", "tag-after-restore"}


def waived(check, g):
    """An approved Waiver that names this release and this check, unexpired at the tag (or now)."""
    if not check.startswith("rel-") or check in NEVER_WAIVED or "release" not in g:
        return False
    as_of = g["release"].get("tag_day", g.get("today"))
    # shortcut: whole-rule Waivers only. Waives links and "items that join later" are not modelled.
    return any(w["type"] == "Waiver" and w["state"] == "Approved" and w["rule"] == check
               and w["release"] == g["release"]["id"] and w["expires"] > as_of for w in g.get("items", {}).values())


def without_legacy(g):
    legacy = {k for k, it in g["items"].items() if it.get("legacy")}
    return {**g, "scope": [i for i in g.get("scope", []) if i not in legacy],
            "items": {k: it for k, it in g["items"].items() if k not in legacy},
            "links": [l for l in g.get("links", []) if l[0] not in legacy and l[2] not in legacy]}


def evaluate(check, rule, g):
    """Apply the legacy-settled exclusion (D-215) and the Waiver (D-96) around one rule."""
    if check in READS_LEGACY or check in NO_POPULATION or "items" not in g:
        result = rule(g)
    else:
        result = rule(without_legacy(g))
        if result == "indeterminate" and rule(g) != "indeterminate":
            result = "not applicable"  # the exclusion alone emptied a coverage check
    return "waived" if result == "fail" and waived(check, g) else result


# check -> (current rule, {fix that the "old" value predates: rule before that fix})
CHECKS = {
    "decisions-approved": (decisions_approved, {"D-183": decisions_approved_old}),
    "risks-discharged": (risks_discharged, {"D-183": risks_discharged_old}),
    "change-request-merge": (cr_merge, {"D-183": cr_merge_old}),
    "rel-crs-merged": (rel_crs_merged, {"D-183": rel_crs_merged_before_d183, "D-231": rel_crs_merged_before_d231}),
    "restore-start": (restore_start, {"D-183": restore_start_old}),
    "show-id": (show_id, {"D-231": show_id_old}),
    "replay": (replay, {"D-231": replay_old}),
    "acs-met": (acs_met, {}),
    "rule-t": (rule_t, {}),
    "wbs-done": (wbs_done, {}),
    "defects-closed": (defects_closed, {}),
    "execution-gate": (execution_gate, {}),
    "G-IDS": (g_ids, {}),
    "G-REL": (g_rel, {}),
    "G-DEC-STATUS": (g_dec_status, {}),
    "G-REQ-SRC": (g_req_src, {}),
    "G-TRACE": (g_trace, {}),
    "G-COMPLETE": (g_complete, {}),
    "rel-scope-verified": (rel_scope_verified, {}),
    "rel-defects-closed": (defects_closed, {}),
    "rel-acs-met": (rel_acs_met, {}),
    "rel-combined-e2e": (rel_combined_e2e, {}),
    "rel-regression-passed": (rel_regression_passed, {}),
    "rel-sprints-closed": (rel_sprints_closed, {}),
    "rel-production-bugs": (rel_production_bugs, {}),
    "rel-untracked": (rel_untracked, {}),
    "rel-unverified-merge": (rel_unverified_merge, {}),
    "rel-hotfix-merged": (rel_hotfix_merged, {}),
    "rel-scope-in-tag": (rel_scope_in_tag, {}),
    "promotion-row": (promotion_row, {}),
    "release-promotion": (release_promotion, {}),
    "restore-pick": (restore_pick, {}),
    "tag-after-restore": (tag_after_restore, {}),
}
# H.6 step 1 names counterexamples for these checks (D-183, D-231).
NEEDS_COUNTER = {"decisions-approved", "risks-discharged", "change-request-merge", "rel-crs-merged",
                 "restore-start", "show-id", "replay"}


# --- definition lookups (names and move actors only) -----------------------------
def move_who(definition, g):
    t = next(t for t in definition["types"] if t["name"] == g["type"])
    who = {w.split(" (")[0] for m in t["moves"] if m["to"] == g["to"] for w in m["who"]}
    return "allowed" if g["actor"] in who else "refused"


def link_names():
    names = set()
    for line in LINKS_DOC.read_text().splitlines():
        m = re.match(r"\| ([A-Z][A-Za-z ,/]+?) \|", line)
        if m:
            names |= {n.strip() for n in re.split(r"[,/]", m.group(1))}
    return names


def name_errors(ex, definition, links):
    states = {t["name"]: {s["name"] for s in t["states"]} for t in definition["types"]}
    errs = []
    g = ex["given"]
    for it in g.get("items", {}).values():
        if it["type"] not in states:
            errs.append(f"{ex['id']}: unknown type {it['type']}")
        elif it["state"] not in states[it["type"]] and not it.get("bad_state"):  # G-DEC-STATUS needs one
            errs.append(f"{ex['id']}: {it['type']} has no state {it['state']}")
    for _, k, _ in g.get("links", []):
        if k not in links:
            errs.append(f"{ex['id']}: unknown link {k}")
    if ex["check"] == "move-who" and g["type"] not in states:
        errs.append(f"{ex['id']}: unknown type {g['type']}")
    return errs


def run(examples, definition, links):
    errs = []
    for ex in examples:
        errs += name_errors(ex, definition, links)
        g = ex["given"]
        if ex["check"] == "move-who":
            got = move_who(definition, g)
            if got != ex["then"]:
                errs.append(f"{ex['id']}: expected {ex['then']}, the definition gives {got}")
            continue
        check = ex["check"]
        cur, olds = CHECKS[check]
        got = evaluate(check, cur, g)
        if got != ex["then"]:
            errs.append(f"{ex['id']}: expected {ex['then']}, the current rule gives {got}")
        old = olds.get(ex.get("fix"))
        if "old" in ex and old is None:
            errs.append(f"{ex['id']}: names no fix with an old rule ({ex.get('fix')})")
        elif "old" in ex and evaluate(check, old, g) != ex["old"]:
            errs.append(f"{ex['id']}: expected old {ex['old']}, the old rule gives {evaluate(check, old, g)}")
        if ex.get("counter") and ex.get("old") in (None, ex["then"]):
            errs.append(f"{ex['id']}: a counterexample needs an old result that differs")
    return errs


def coverage_errors(examples):
    """Each check needs examples with at least two results, so an always-same rule cannot pass.
    A check in NEEDS_COUNTER also needs a counterexample, and a plain twin for each of its results."""
    errs = []
    for check in CHECKS:
        exs = [e for e in examples if e["check"] == check]
        if len({e["then"] for e in exs}) < 2:
            errs.append(f"{check}: needs examples with at least two results")
        counters = {e["then"] for e in exs if e.get("counter")}
        others = {e["then"] for e in exs if not e.get("counter")}
        if check in NEEDS_COUNTER and not counters:
            errs.append(f"{check}: needs a counterexample")
        errs += [f"{check}: no twin with a result other than {r}" for r in counters if not others - {r}]
    return errs


def selftest(examples, definition, links):
    """Replace each rule by every constant answer. The suite must catch each one."""
    answers = {e["then"] for e in examples}
    missed = []
    for check, (rule, olds) in CHECKS.items():
        for answer in answers:
            CHECKS[check] = (lambda g, a=answer: a, olds)
            if not run([e for e in examples if e["check"] == check], definition, links):
                missed.append(f"selftest: a rule that always answers {answer} passes {check}")
        CHECKS[check] = (rule, olds)
    return missed


def main():
    examples = yaml.safe_load(EXAMPLES.read_text())
    definition = yaml.safe_load(DEFINITION.read_text())
    links = link_names()
    errs = run(examples, definition, links) + coverage_errors(examples) + selftest(examples, definition, links)
    for e in errs:
        print(e)
    counters = sum(1 for e in examples if e.get("counter"))
    print(f"{len(examples)} examples, {counters} counterexamples, {len(errs)} errors")
    sys.exit(1 if errs else 0)


main()
