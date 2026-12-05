"""S4 verdict and shape check (D-253). Also the first form of the S4 contract test: it checks a recorded
payload against the shape and the detection rules that S4 fixes.

  analyze-s4.py attempt <stub-work>                       verdict of one model-run attempt (D-252 P14)
  analyze-s4.py dialogs --out <file> [--cc <cc-log>] [--oc <oc-log>] [--oc-forms <oc-forms>]
                        [--attempt cc=<stub-work>] [--attempt oc=<stub-work>]
                                                          answer shapes, detection and attempt verdicts
  analyze-s4.py --selftest

The output holds key paths, types and counts only, never payload values, paths or ids, so it can be committed
after scan-results.py and a manual read. Each question's kind comes from the label that starts its question
text, as the runbook prompt asks: "S4 NORMAL", "S4 HOOK", "S4 MODEL", "S4 TIMEOUT", "S4 API", "S4 WAIT". The questions that the
model writes are left out of the shape. A pre-fill puts "Approve"; when a dialog shows anyway, the operator answers
"Reject", so a "Reject" answer marks a pre-fill that had no effect.
"""
import json
import sys
from collections import defaultdict
from pathlib import Path

KINDS = ["S4 NORMAL", "S4 HOOK", "S4 MODEL", "S4 TIMEOUT", "S4 API", "S4 WAIT"]
REPEATS = {"S4 NORMAL": 5, "S4 HOOK": 3, "S4 MODEL": 3, "S4 TIMEOUT": 3, "S4 API": 3, "S4 WAIT": 1}
PREFILLS = ("S4 HOOK", "S4 MODEL")
WAIT_S = 600  # OpenCode has no question timeout setting: an untouched dialog must stay unanswered this long
# Fields that differ on every call or carry local data; never discriminators, never printed.
VOLATILE = {"t", "session_id", "sessionID", "prompt_id", "transcript_path", "cwd", "scratchpad_dir", "tool_use_id",
            "id", "messageID", "callID", "duration_ms", "created", "updated", "location", "effort", "agent_id"}


# ---------- model-run attempts ----------

def attempt_verdict(stub: Path) -> dict:
    res_file = stub / "attempt-result.json"
    if not res_file.exists():
        return {"ran": False, "credential": "unproved", "capture": "unproved", "note": "the attempt script did not run"}
    res = json.loads(res_file.read_text())
    caps = [json.loads(line) for line in (stub / "captures.jsonl").read_text().splitlines()] \
        if (stub / "captures.jsonl").exists() else []
    cred = {"read": "works"}.get(res["credential"], "blocked" if res["credential"].startswith(("blocked", "refused"))
                                  else "unproved")
    vias = sorted({c["via"] for c in caps if c["t"] >= res["t"] - 60})
    host = (stub / "host-version.txt").read_text().strip() if (stub / "host-version.txt").exists() else "unknown"
    return {"ran": True, "host_version": host, "run_by": res.get("chain", [])[:4],
            "credential_read": res["credential"], "credential": cred,
            "capture_cli": res.get("capture_cli"), "capture_socket": res.get("capture_socket"),
            "stub_logged": vias, "capture": "works" if vias else "blocked"}


# ---------- answer shapes ----------

def shape(value, path: str = "") -> set:
    """Key paths with leaf types. Keys under 'answers' are question texts, so they become '*'."""
    if isinstance(value, dict):
        out = set()
        for k, v in value.items():
            if k in VOLATILE or k == "questions":
                continue
            key = "*" if path.endswith("answers") else k
            out |= shape(v, f"{path}.{key}" if path else key)
        return out or {f"{path}:{{}}"}
    if isinstance(value, list):
        out = set()
        for v in value:
            out |= shape(v, f"{path}[]")
        return out or {f"{path}:[]"}
    return {f"{path}:{type(value).__name__}"}


def flags(value, path: str = "") -> set:
    """Booleans, nulls and the event names: the small values that can tell kinds apart."""
    if isinstance(value, dict):
        out = set()
        for k, v in value.items():
            if k not in VOLATILE and "question" not in k:
                out |= flags(v, f"{path}.{k}" if path else k)
        return out
    if isinstance(value, list):
        return set().union(*(flags(v, f"{path}[]") for v in value)) if value else set()
    if isinstance(value, bool) or value is None or path.endswith(("hook_event_name", "status", "kind", "type")):
        return {f"{path}={value}"}
    return set()


def kind_of(questions: list) -> str | None:
    text = " ".join(q.get("question", "") for q in questions or [])
    return next((k for k in KINDS if text.startswith(k) or f" {k}" in text), None)


def answer_values(a: dict) -> set:
    """The answer strings in the post payload and the form replies (used for the Reject marker only)."""
    found: set = set()

    def walk(v, under: bool) -> None:
        if isinstance(v, dict):
            for k, x in v.items():
                walk(x, under or k in ("answers", "answer"))
        elif isinstance(v, list):
            for x in v:
                walk(x, under)
        elif under and isinstance(v, str):
            found.add(v)
    walk([a["post"], *a.get("settled", [])], False)
    return found


def cc_answers(lines: list[dict]) -> list[dict]:
    calls = defaultdict(dict)
    for e in lines:
        p = e.get("payload")
        if e.get("probe") != "log" or not p:
            continue
        calls[p.get("tool_use_id")][p["hook_event_name"]] = p
    out = []
    for c in calls.values():
        pre, post = c.get("PreToolUse"), c.get("PostToolUse") or c.get("PostToolUseFailure")
        k = kind_of(((pre or post or {}).get("tool_input") or {}).get("questions"))
        if k:
            out.append({"kind": k, "pre": pre or {}, "post": post or {}})
    return out


def oc_answers(lines: list[dict]) -> list[dict]:
    before = {e["payload"]["id"]: e for e in lines if e["kind"] == "tool.before"}
    after = {e["payload"]["id"]: e for e in lines if e["kind"] == "tool.after"}
    events = [e for e in lines if e["kind"] == "event"]
    # OpenCode 2.4.3 sends no form.created to plugins; oc-forms.py reads open forms from the local API instead.
    forms = {e["payload"]["id"]: {"t": e["t"], "form": e["payload"]} for e in lines if e["kind"] == "form.pending"}
    forms |= {ev["payload"]["data"]["id"]: {"t": ev["t"], "form": ev["payload"]["data"]}
              for ev in events if ev["payload"].get("type") == "form.created"}
    out = []
    for call_id, b in before.items():
        k = kind_of(b["payload"].get("input", {}).get("questions"))
        if not k:
            continue
        mine = [f for f, x in forms.items()
                if (x["form"].get("metadata") or {}).get("tool", {}).get("id") == call_id
                and x["form"]["metadata"].get("kind") == "question"]
        settle = [ev for ev in events if ev["payload"]["type"] in ("form.replied", "form.cancelled")
                  and ev["payload"]["data"]["id"] in mine]
        created_t = forms[mine[0]]["t"] if mine else b["t"]
        out.append({"kind": k, "pre": b["payload"], "post": after.get(call_id, {}).get("payload", {}),
                    "form_belongs": len(mine) == 1, "settled": [s["payload"] for s in settle],
                    "unanswered_s": (min([s["t"] for s in settle] + [after.get(call_id, {"t": 10**13})["t"]]) - created_t) / 1000})
    return out


def features(a: dict) -> set:
    f = {f"pre.{x}" for x in shape(a["pre"]) | flags(a["pre"])} | {f"post.{x}" for x in shape(a["post"]) | flags(a["post"])}
    for s in a.get("settled", []):
        f |= {f"reply.{x}" for x in shape(s) | flags(s)}
    return f


def host_report(answers: list[dict]) -> dict:
    by_kind = defaultdict(list)
    for a in answers:
        by_kind[a["kind"]].append(a)
    normal = [features(a) for a in by_kind.get("S4 NORMAL", [])]
    rep = {}
    for k, all_items in by_kind.items():
        items = [a for a in all_items if k not in PREFILLS or "Reject" not in answer_values(a)]
        if k in PREFILLS and not items:  # every dialog showed: this pre-fill route has no effect on this version
            rep[k] = {"repeats": len(all_items), "needed": REPEATS[k], "stable": True, "not_applicable": True}
            continue
        if len(items) != len(all_items):  # took effect on some repeats only
            rep[k] = {"repeats": len(all_items), "needed": REPEATS[k], "stable": False, "took_effect": len(items)}
            continue
        feats = [features(a) for a in items]
        stable = all(x == feats[0] for x in feats)
        r = {"repeats": len(items), "needed": REPEATS[k], "stable": stable, "shape": sorted(feats[0]) if stable else None}
        if k != "S4 NORMAL" and normal:
            in_all, in_none = set.intersection(*feats), set.union(*normal)
            only_here = sorted(in_all - in_none)
            only_normal = sorted(set.intersection(*normal) - set.union(*feats))
            r["detect_by"] = only_here + [f"absent {x}" for x in only_normal]
        if "form_belongs" in items[0]:
            r["form_belongs"] = sum(a["form_belongs"] for a in items)
        if k == "S4 WAIT":
            r["unanswered_s"] = [round(a["unanswered_s"]) for a in items]
        rep[k] = r
    return rep


def verdict(rep: dict, host: str) -> dict:
    """Binary S4 answer part for one host and system, as fixed in spikes.yaml."""
    def ok(k: str) -> bool:
        r = rep.get(k)
        if not (r and r["repeats"] >= r["needed"] and r["stable"]):
            return False
        return k == "S4 NORMAL" or bool(r.get("not_applicable") or r.get("detect_by"))
    parts = {"shape": ok("S4 NORMAL")}
    if host == "cc":
        parts |= {"prefill_hook": ok("S4 HOOK"), "prefill_model": ok("S4 MODEL"), "timeout": ok("S4 TIMEOUT")}
    else:
        n = rep.get("S4 NORMAL", {})
        parts |= {"form_belongs": n.get("form_belongs") == n.get("repeats") and bool(n.get("repeats")),
                  "prefill_api": ok("S4 API"),
                  "timeout": bool(rep.get("S4 WAIT") and all(s >= WAIT_S for s in rep["S4 WAIT"]["unanswered_s"]))}
    return {**parts, "answer_part_pass": all(parts.values())}


def load(path: str) -> list[dict]:
    p = Path(path)
    return [json.loads(x) for x in p.read_text().splitlines() if x.strip()] if path and p.is_file() else []


def dialogs(args: list[str]) -> None:
    def opt(name: str) -> str:
        return args[args.index(name) + 1] if name in args else ""
    result: dict = {"attempts": {}}
    for i, a in enumerate(args):
        if a == "--attempt":
            host, stub = args[i + 1].split("=", 1)
            result["attempts"][host] = attempt_verdict(Path(stub))
    for host, lines, fn in (("cc", load(opt("--cc")), cc_answers),
                            ("oc", load(opt("--oc")) + load(opt("--oc-forms")), oc_answers)):
        if lines:
            rep = host_report(fn(lines))
            result[host] = {"kinds": rep, "verdict": verdict(rep, host)}
    Path(opt("--out")).write_text(json.dumps(result, indent=1, sort_keys=True))
    print(json.dumps({h: r["verdict"] for h, r in result.items() if h != "attempts"}, indent=1))


# ---------- self-test ----------

def selftest() -> None:
    def cc(kind: str, i: int, answers: bool = False, value: str = "Approve", multi: bool = True) -> list[dict]:
        item = {"question": f"{kind} {i}: ok?", "header": "S4", "options": [{"label": "Approve"}]}
        q = {"questions": [{**item, "multiSelect": False} if multi else item]}
        pre_in = {**q, "answers": {"x": "Approve"}} if answers else q
        resp = {"answers": {f"{kind} {i}: ok?": value}, "timedOut": kind == "S4 TIMEOUT"}
        return [{"probe": "log", "payload": {"hook_event_name": "PreToolUse", "tool_use_id": f"{kind}{i}", "tool_input": pre_in}},
                {"probe": "log", "payload": {"hook_event_name": "PostToolUse", "tool_use_id": f"{kind}{i}", "tool_input": q,
                                             "tool_response": resp}}]
    # the model's own question fields (multiSelect left out once) must not break the shape
    normal = [x for i in range(5) for x in cc("S4 NORMAL", i, multi=i != 3)]
    lines = normal + [x for i in range(3) for x in cc("S4 TIMEOUT", i)]
    lines += [x for i in range(3) for x in cc("S4 MODEL", i, answers=True)]
    lines += [x for i in range(3) for x in cc("S4 HOOK", i)]  # identical to normal: must not be detectable
    rep = host_report(cc_answers(lines))
    v = verdict(rep, "cc")
    assert v["shape"] and v["timeout"] and v["prefill_model"], v
    assert not v["prefill_hook"] and not v["answer_part_pass"], v
    assert "post.tool_response.timedOut=True" in rep["S4 TIMEOUT"]["detect_by"], rep["S4 TIMEOUT"]
    assert all("Approve" not in s and "ok?" not in s for s in rep["S4 NORMAL"]["shape"]), "no values in the shape"
    # a pre-fill that never takes effect (the operator answered Reject each time) is not applicable
    na = normal + [x for i in range(3) for x in cc("S4 HOOK", i, value="Reject")]
    assert verdict(host_report(cc_answers(na)), "cc")["prefill_hook"]
    mixed = normal + [x for i in range(3) for x in cc("S4 HOOK", i, value="Reject" if i else "Approve")]
    assert not verdict(host_report(cc_answers(mixed)), "cc")["prefill_hook"]

    def oc(kind: str, i: int, t0: int, gap: int, belongs: bool = True) -> list[dict]:
        call = f"call{kind}{i}"
        form = {"id": f"f{call}", "sessionID": "s", "title": "Questions", "fields": [],
                "metadata": {"kind": "question", "tool": {"messageID": "m", "id": call if belongs else "other"}}}
        return [{"t": t0, "kind": "tool.before", "payload": {"id": call, "tool": "question",
                 "input": {"questions": [{"question": f"{kind} {i}: ok?"}]}}},
                {"t": t0 + 1, "kind": "form.pending", "payload": form},  # as oc-forms.py writes it
                {"t": t0 + gap, "kind": "event", "payload": {"type": "form.replied",
                 "data": {"id": f"f{call}", "sessionID": "s", "answer": {"q0": "Approve"}}}},
                {"t": t0 + gap + 1, "kind": "tool.after", "payload": {"id": call, "status": "completed",
                 "result": {"metadata": {"answers": [["Approve"]]}}}}]
    lines = [x for i in range(5) for x in oc("S4 NORMAL", i, i * 10**6, 5000)]
    lines += [x for i in range(3) for x in oc("S4 API", i, 10**7 + i * 10**6, 5000)]
    lines += oc("S4 WAIT", 0, 10**8, 601_000)
    v = verdict(host_report(oc_answers(lines)), "oc")
    assert v["shape"] and v["form_belongs"] and v["timeout"] and not v["prefill_api"], v
    lines = [x for i in range(5) for x in oc("S4 NORMAL", i, i * 10**6, 5000, belongs=i != 2)]
    assert not verdict(host_report(oc_answers(lines)), "oc")["form_belongs"]
    assert not verdict(host_report(oc_answers(oc("S4 WAIT", 0, 0, 300_000))), "oc")["timeout"]
    print("selftest: ok")


def main() -> None:
    if "--selftest" in sys.argv:
        return selftest()
    if sys.argv[1] == "attempt":
        print(json.dumps(attempt_verdict(Path(sys.argv[2])), indent=1))
    elif sys.argv[1] == "dialogs":
        dialogs(sys.argv[2:])


if __name__ == "__main__":
    main()
