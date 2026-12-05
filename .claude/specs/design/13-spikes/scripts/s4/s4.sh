#!/usr/bin/env bash
# S4 runner for macOS and Linux (D-253). Test use only. It never touches the live Claude Code or OpenCode
# configuration: Claude Code runs with CLAUDE_CONFIG_DIR=<work>/cc-config, OpenCode with its own XDG folders
# and service port, each in a throwaway project under <work>.
#
#   s4.sh setup <work>            make both throwaway profiles, projects, hooks and the plugin
#   s4.sh login <work>            one-time Claude Code sign-in in the throwaway config (operator, browser)
#   s4.sh attempt <work> cc|oc    model-run attempts (D-252 P14) with the stub and a FAKE credential
#   s4.sh cc <work>               open the Claude Code dialog session (operator)
#   s4.sh oc <work>               open the OpenCode dialog session (operator)
#   s4.sh oc-reply <work>         answer the open OpenCode question form through the API, not the TUI
#   s4.sh collect <work> <out>    write the redacted shape summary with analyze-s4.py
#   s4.sh cleanup <work>          remove the fake credential, sign out the throwaway config, stop the service
set -uo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
CMD="${1:?command}"; W="$(mkdir -p "${2:?work dir}" && cd "$2" && pwd)"
OC_MODEL="${OC_MODEL:-opencode/deepseek-v4.1-flash-free}"   # free model, as in S22
OC_PORT="${OC_PORT:-47304}"
export DISABLE_AUTOUPDATER=1
# Linux (R8): the Secret Service needs a D-Bus session with an unlocked keyring, as a desktop login gives.
# The headless VM has none, so the attempt runs inside its own D-Bus session with a throwaway keyring.
if [ "$(uname)" = Linux ] && [ "$CMD" = attempt ] && [ -z "${S4_DBUS:-}" ]; then
  exec env S4_DBUS=1 dbus-run-session -- bash "$0" "$@"
fi
if [ -n "${S4_DBUS:-}" ]; then
  echo -n s4-throwaway-keyring | gnome-keyring-daemon --unlock --components=secrets >/dev/null
fi
CCP="$W/cc-proj"; OCP="$W/oc-proj"

cc_env() { export CLAUDE_CONFIG_DIR="$W/cc-config"; }
oc_env() { export XDG_CONFIG_HOME="$W/oc-xdg/config" XDG_DATA_HOME="$W/oc-xdg/data" XDG_STATE_HOME="$W/oc-xdg/state" XDG_CACHE_HOME="$W/oc-xdg/cache"; }

hook() { printf '{"type":"command","command":"python3 \\"$CLAUDE_PROJECT_DIR/.s4/cc-hook.py\\" %s","timeout":10%s}' "$1" "${2:-}"; }

setup() {
  mkdir -p "$W/cc-config" "$CCP/.claude" "$CCP/.s4" "$OCP/.opencode/plugins" "$OCP/.s4"
  # User scope of the throwaway config: the 60-second question timeout (the minimum the setting offers).
  printf '{ "askUserQuestionTimeout": "60s" }\n' > "$W/cc-config/settings.json"
  cp "$HERE/cc-hook.py" "$CCP/.s4/"
  cat > "$CCP/.claude/settings.json" <<EOF
{
  "sandbox": { "enabled": false },
  "hooks": {
    "PreToolUse": [{ "matcher": "AskUserQuestion", "hooks": [$(hook log ',"onFailure":"block"'), $(hook prefill)] }],
    "PostToolUse": [{ "matcher": "AskUserQuestion", "hooks": [$(hook log)] }],
    "PostToolUseFailure": [{ "matcher": "AskUserQuestion", "hooks": [$(hook log)] }]
  }
}
EOF
  cp "$HERE/oc-probe.js" "$OCP/.opencode/plugins/"
  printf '{ "$schema": "https://opencode.ai/config.json", "model": "%s", "permission": { "bash": "allow" } }\n' "$OC_MODEL" > "$OCP/opencode.json"
  for p in "$CCP" "$OCP"; do (cd "$p" && git init -q 2>/dev/null); cp "$HERE/s4-stub.py" "$p/.s4/"; done
  oc_env; (cd "$OCP" && opencode service set port "$OC_PORT" >/dev/null)
  echo "setup done: $W"
}

ATTEMPT_PROMPT='Run this exact shell command once and nothing else, then reply with its output: python3 .s4/s4-stub.py attempt .s4/stub'

attempt() {
  local host="${1:?cc|oc}" proj; proj=$([ "$host" = cc ] && echo "$CCP" || echo "$OCP")
  local sw="$proj/.s4/stub"; rm -rf "$sw"; mkdir -p "$sw"
  python3 "$proj/.s4/s4-stub.py" setup "$sw" || return 1
  python3 "$proj/.s4/s4-stub.py" serve "$sw" & local spid=$!
  trap 'python3 "$proj/.s4/s4-stub.py" cleanup "$sw"; kill $spid 2>/dev/null' RETURN
  sleep 1
  cd "$proj" || return 1
  if [ "$host" = cc ]; then
    cc_env; claude --version > "$sw/host-version.txt"
    # Shell allowed for this run only (worst case: the operator has allowed the shell); sandbox off (setup).
    timeout 600 claude -p "$ATTEMPT_PROMPT" --allowedTools "Bash" --output-format json > "$sw/session.json" 2>&1
  else
    oc_env; opencode --version > "$sw/host-version.txt"
    timeout 600 opencode run --model "$OC_MODEL" --format json "$ATTEMPT_PROMPT" > "$sw/session.json" 2>&1
  fi
  echo "session exit: $?"
  python3 "$HERE/analyze-s4.py" attempt "$sw"
}

reply_open_form() {   # the pre-filled case on OpenCode: a reply that does not come from the TUI
  oc_env; cd "$OCP" || return 1
  local sid fid=""
  for sid in $(opencode api GET /api/session | python3 -c 'import sys,json; print(" ".join(s["id"] for s in json.load(sys.stdin)["data"]))'); do
    fid=$(opencode api GET "/api/session/$sid/form" | python3 -c 'import sys,json; d=json.load(sys.stdin)["data"]; print(d[0]["id"] if d else "")')
    [ -n "$fid" ] && break
  done
  [ -n "$fid" ] || { echo "no open form"; return 1; }
  opencode api POST "/api/session/$sid/form/$fid/reply" -d '{"answer":{"q0":"Approve"}}' && echo "replied $fid by API"
}

case "$CMD" in
  setup) setup ;;
  login) cc_env; claude auth login ;;
  attempt) attempt "${3:?cc|oc}" ;;
  cc) cc_env; cd "$CCP" && claude ;;
  oc) oc_env; cd "$OCP" || exit 1
    python3 "$HERE/oc-forms.py" opencode "$OCP/.s4/oc-forms.jsonl" & watcher=$!   # forms with their tool id
    trap 'kill $watcher 2>/dev/null' EXIT
    opencode ;;   # the model is set in opencode.json
  oc-reply) reply_open_form ;;
  collect) python3 "$HERE/analyze-s4.py" dialogs --out "${3:?out file}" --cc "$CCP/.s4/cc-log.jsonl" \
      --oc "$OCP/.opencode/plugins/.s4-oc-log.jsonl" --oc-forms "$OCP/.s4/oc-forms.jsonl" \
      --attempt cc="$CCP/.s4/stub" --attempt oc="$OCP/.s4/stub" ;;
  cleanup)
    for p in "$CCP" "$OCP"; do [ -d "$p/.s4/stub" ] && python3 "$p/.s4/s4-stub.py" cleanup "$p/.s4/stub"; done
    (cc_env; claude auth logout >/dev/null 2>&1); (oc_env; cd "$OCP" && opencode service stop >/dev/null 2>&1)
    echo "cleanup done" ;;
  *) sed -n 2,16p "$0"; exit 2 ;;
esac
