"""S4 Claude Code hook probe (D-253, spike S4). Test use only, in a throwaway project and config folder.

Usage (from the project's .claude/settings.json): python3 cc-hook.py log|prefill
- log: appends {t, payload} (the full hook payload from stdin) to .s4/cc-log.jsonl in the project. It makes no
  decision, so the call goes on as usual. It is registered with onFailure "block" on PreToolUse.
- prefill: stands for another hook that answers the question for the operator (the documented route:
  permissionDecision "allow" with updatedInput.answers). It acts only on questions whose header or text
  holds "S4 HOOK" and picks the first option. It logs what it returned.
"""
import json
import os
import sys
import time
from pathlib import Path

MARK = "S4 HOOK"


def log(entry: dict) -> None:
    root = Path(os.environ.get("CLAUDE_PROJECT_DIR", "."))
    (root / ".s4").mkdir(exist_ok=True)
    with open(root / ".s4" / "cc-log.jsonl", "a") as f:
        f.write(json.dumps({"t": time.time(), **entry}) + "\n")


def prefill_output(payload: dict) -> dict | None:
    questions = (payload.get("tool_input") or {}).get("questions") or []
    if not any(MARK in (q.get("header", "") + q.get("question", "")) for q in questions):
        return None
    answers = {q["question"]: q["options"][0]["label"] for q in questions}
    return {"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "allow",
                                   "updatedInput": {**payload["tool_input"], "answers": answers}}}


def selftest() -> None:
    q = {"question": "Pick?", "header": MARK, "options": [{"label": "A"}, {"label": "B"}]}
    out = prefill_output({"tool_input": {"questions": [q]}})
    assert out["hookSpecificOutput"]["updatedInput"]["answers"] == {"Pick?": "A"}
    assert prefill_output({"tool_input": {"questions": [{**q, "header": "Normal"}]}}) is None
    print("selftest: ok")


def main() -> None:
    if sys.argv[1] == "--selftest":
        return selftest()
    payload = json.load(sys.stdin)
    if sys.argv[1] == "prefill":
        out = prefill_output(payload)
        log({"probe": "prefill", "returned": out})
        if out:
            print(json.dumps(out))
        return
    log({"probe": "log", "payload": payload})


if __name__ == "__main__":
    main()
