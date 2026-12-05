# /// script
# requires-python = ">=3.11"
# dependencies = ["pyyaml==6.0.2"]
# ///
"""Clause-drop check for examples.py (D-232): remove one clause of one rule at a time.
The examples must catch every version. Only an example that gives the wrong answer counts as caught.
Usage: uv run mutants.py
"""
import contextlib
import io
import re
from pathlib import Path

SRC = Path(__file__).resolve().parent / "examples.py"
text = SRC.read_text()
M = [
 ('ends += [e for s, _, t in g.get("refs", [])', 'ends += [e for s, _, t in []'),
 ('g.get("verdicts", []) + g.get("results", [])', '[]'),
 ('READS_LEGACY = {"G-IDS", "G-REL"}', 'READS_LEGACY = {"G-REL"}'),
 ("f\"{it['type']}[{it.get('kind')}]\"", "f\"{it['type']}[Requirement]\""),
 ('d["state"] not in DECISION_STATES or ', ''),
 (' or (d["tier"] == "Decision" and d["state"] == "Draft")', ''),
 ('not s.get("source_kind") or ', ''),
 ('str(s.get("source_span") or "").strip()', 'str(s.get("source_span") or "")'),
 ('parent and ready_ac', 'ready_ac'),
 (' and items[a]["state"] == "Ready"', ''),
 (' and decision_leg', ''),
 (' or not s.get("mvp")', ''),
 ('s.get("kind") not in REQUIREMENT_KINDS or ', ''),
 ('it.get("placeholders", 0) or ', ''),
 (' and target.get("kind") == "Question"', ''),
 (' and target["state"] != "Closed"', ''),
 ('or items[i].get("regressed")', 'or False'),
 ('disposition(items[i]) not in DELIVERED or ', ''),
 ('("Hotfix", "Patch")', '()'),
 ('if any(s not in g["scope"] for sp in splits for s in sp["stories"]):', 'if False:'),
 ('return empty_reading(g)\n    return "pass" if all(criterion_met', 'pass\n    return "pass" if all(criterion_met'),
 ('if not pop:\n        return empty_reading(g)\n    # §6.5', 'if False:\n        return empty_reading(g)\n    # §6.5'),
 ('return "indeterminate" if has_req else "not applicable"', 'return "indeterminate"'),
 ('return "indeterminate" if has_req else "not applicable"', 'return "not applicable"'),
 ('return set(g["scope"]) | descendants(g, g["scope"])', 'return set(g["scope"])'),
 (' and trusted[-1]["manifest"] == g["manifest"]', ''),
 ('if r["trusted"]]', ']'),
 ('trusted[-1]["outcome"]', 'trusted[0]["outcome"]'),
 ('if not any(items[c].get("test_type") == "e2e" for c in suite):', 'if not suite:'),
 (' and r["ref"] == g["release_ref"]', ''),
 ('on_ref[-1]["outcome"] != "Pass"', 'on_ref[-1]["outcome"] == "Fail"'),
 ('("Closed", "Cancelled")', '("Closed",)'),
 (' and not c.get("chore")', ''),
 (' and not c.get("bot")', ''),
 (' and not c.get("checked")', ''),
 (' and not c.get("accepted")', ''),
 (' and h["tag_commit"] not in g["ref_ancestors"]', ''),
 ('g["items"][i]["merge_commit"] not in g["ref_ancestors"]', 'False'),
 ('it["severity"] in (1, 2)\n', 'True\n'),
 ('\n               and w["release"] == g["release"]["id"] and w["expires"] > as_of', '\n               and w["expires"] > as_of'),
 (' and w["expires"] > as_of', ''),
 ('g["release"].get("tag_day", g.get("today"))', 'g.get("today")'),
 (' or check in NEVER_WAIVED', ''),
 ('w["rule"] == check', 'True'),
 ('result = "not applicable"', 'pass'),
 ('result = rule(without_legacy(g))', 'result = rule(g)'),
]
M += [
 ('("Approved", "Implemented")', '("Approved", "Implemented", "Deferred")'),
 ('k in ("Related", "Mitigates")}', 'k in ("Mitigates",)}'),
 ('targets |= {s for s, k, t in g["links"] if t in scope and k == "Related"}', 'pass'),
 ('g["items"][r]["state"] == "Active"\n', 'True\n'),
 ('if g["items"][ev]["type"] == "Acceptance Criterion":', 'if False:'),
 ('any(discharges_now(g, e) for e in dischargers(g, r))', 'bool(dischargers(g, r))'),
 ('all(e.get("applied") for e in g["change_set"])', 'True'),
 ('if it["state"] == "Approved":\n            return "fail"', 'if False:\n            return "fail"'),
 ('and disposition(c) == "Merged"', ''),
 ('if partly_revoked and not merged_fix:', 'if False:'),
 ('if r["offsite"]) + 1', ') + 1'),
 ('ok = any(r["offsite"] and ', 'ok = any('),
 ('return "inbox" if g["record_epoch"] < g["server_epoch"] else replay_old(g)', 'return replay_old(g)'),
 ('and r["revision"] == rev', ''),
 ('and not r.get("retracted")]', ']'),
 ('and v["writer"] in ("VE", "OP")', ''),
 ('return v["criterion_revision"] == g["items"][a]["revision"]', 'return True'),
 ('v["evidence"] in tested_by(g, a) and ', ''),
 ('if not cases:\n        return "indeterminate"', 'if False:\n        return "indeterminate"'),
 ('("Closed", "Deferred")', '("Closed", "Deferred", "Resolved")'),
 ('it.get("found_in") in scope', 'False'),
 ('and GATE_BLOCKS[items[x]["gate_kind"]] == g["move_to"]', ''),
 ('items[x]["state"] == "Active" and ', ''),
]
M += [
 ('w["state"] == "Approved" and w["rule"]', 'w["rule"]'),
 ('disposition(items[i]) not in DELIVERED', 'disposition(items[i]) is None'),
 ('if g["release"]["kind"] != "Release":\n        return "not applicable"', 'if False:\n        return "not applicable"'),
 ('("Hotfix", "Patch")', '("Hotfix",)'),
 ('target = g["items"].get(q)', 'target = g["items"].get(q, {"type": "Issue", "kind": "Question", "state": "Active"})'),
 (' and it.get("regression")]', ']'),
 ('items[a]["type"] == "Acceptance Criterion" and items[a]["state"] == "Ready"', 'items[a]["state"] == "Ready"'),
 ('return "pass" if bound and all', 'return "pass" if all'),
]
M += [
 ('if not g["observable"]:\n        return "Unknown"', 'if False:\n        return "Unknown"'),
 ('if g.get("tag") and g["tag"] != g["tested"]:', 'if False:'),
 ('on_main = g["main"] == g["tested"] or g.get("main_after_tested", False)', 'on_main = g["main"] == g["tested"]'),
 ('on_main = g["main"] == g["tested"] or g.get("main_after_tested", False)', 'on_main = g["main"] == g["tested"] or bool(g.get("tag"))'),
 ('return "Tagged" if g.get("tag") else "Main advanced"', 'return "Tagged"'),
 ('return "Waiting" if g["main"] == g["expected_head"] else "Diverged"', 'return "Waiting"'),
 ('return "Waiting" if g["main"] == g["expected_head"] else "Diverged"', 'return "Diverged"'),
 ('if "Tag elsewhere" in rows:\n        return "Unapproved tag"', 'if False:\n        return "Unapproved tag"'),
 ('("Diverged" in rows or g.get("go_void_or_cancelled"))', '"Diverged" in rows'),
 ('("Diverged" in rows or g.get("go_void_or_cancelled"))', 'True'),
 ('if "Diverged" in rows:\n        return "Go void"', 'if False:\n        return "Go void"'),
 ('if m["complete"] and m["verifies"]]', 'if m["complete"]]'),
 ('if m["complete"] and m["verifies"]]', 'if m["verifies"]]'),
 ('return ok[-1] if ok else "none"', 'return ok[-1] if ok else "m1"'),
 ('if g["on_tested_commit"] and g["go_pending_at_backup"]:', 'if g["go_pending_at_backup"]:'),
 ('if g["on_tested_commit"] and g["go_pending_at_backup"]:', 'if g["on_tested_commit"]:'),
 ('if g["go_valid"]:\n        return "counts"', 'if False:\n        return "counts"'),
]
CAUGHT = re.compile(r"^[A-Z][A-Z0-9]*-\d+: expected ", re.M)  # an example gave the wrong answer
missed = 0
for old, new in M:
    if text.count(old) != 1:
        print(f"NOT UNIQUE ({text.count(old)}):", old[:60]); missed += 1; continue
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        try:
            exec(compile(text.replace(old, new), str(SRC), "exec"), {"__file__": str(SRC), "__name__": "m"})
        except SystemExit:
            pass
        except Exception as e:
            print(f"crash {type(e).__name__}")
    if not CAUGHT.search(out.getvalue()):
        print("SURVIVED:", old[:70]); missed += 1
print(f"{len(M)} mutants, {missed} survived or not unique")
raise SystemExit(1 if missed else 0)
