"""S4 OpenCode form watcher (D-253). OpenCode 2.4.3 sends no form.created event to plugins, and plugins have no
form API (checked on 2026-12-05), so this side process reads each open form, with its metadata.tool.id, from the
local server API while the form is open. Run it in the OpenCode project folder with the throwaway profile set.

Usage: python3 oc-forms.py <opencode-binary> <out.jsonl>    (stop it with Ctrl+C or kill)
Each new form gives one line: {"t": ms, "kind": "form.pending", "payload": <form>}.
"""
import json
import subprocess
import sys
import time

POLL_S = 0.5


def api(binary: str, path: str) -> list:
    r = subprocess.run([binary, "api", "GET", path], capture_output=True, text=True, timeout=20)
    return json.loads(r.stdout).get("data") or [] if r.returncode == 0 and r.stdout.strip() else []


def main() -> None:
    binary, out = sys.argv[1], sys.argv[2]
    seen: set[str] = set()
    while True:
        for s in api(binary, "/api/session"):
            for form in api(binary, f"/api/session/{s['id']}/form"):
                if form["id"] not in seen:
                    seen.add(form["id"])
                    with open(out, "a") as f:
                        f.write(json.dumps({"t": int(time.time() * 1000), "kind": "form.pending", "payload": form}) + "\n")
        time.sleep(POLL_S)


if __name__ == "__main__":
    main()
