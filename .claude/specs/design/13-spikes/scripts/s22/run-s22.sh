#!/usr/bin/env bash
# S22 runner (D-253). Usage: run-s22.sh <work-dir> <model>
# Runs 23 OpenCode sessions with the S22 probe plugin in a throwaway project and a throwaway
# OpenCode profile under <work-dir>. It never touches the live OpenCode configuration.
set -u
W="${1:?work dir}"; MODEL="${2:?model}"
HERE="$(cd "$(dirname "$0")" && pwd)"
export XDG_CONFIG_HOME="$W/xdg/config" XDG_DATA_HOME="$W/xdg/data" XDG_STATE_HOME="$W/xdg/state" XDG_CACHE_HOME="$W/xdg/cache"
P="$W/proj"; OUT="$W/out"
mkdir -p "$XDG_CONFIG_HOME" "$XDG_DATA_HOME" "$XDG_STATE_HOME" "$XDG_CACHE_HOME" "$P/.opencode/plugins" "$OUT"
cp "$HERE/s22-probe.js" "$P/.opencode/plugins/"
printf '{ "$schema": "https://opencode.ai/config.json", "permission": { "bash": "allow" } }\n' > "$P/opencode.json"
cd "$P" || exit 1
rm -f .opencode/plugins/.s22-log.jsonl "$OUT"/run-*.txt

prompt() { echo "Run this exact bash command and nothing else: python3 -c 'import time;print(\"$1\", time.time())'"; }
one() { timeout 300 opencode run --model "$MODEL" "$(prompt "$1")" > "$OUT/run-$1.txt" 2>&1; }

opencode service stop >/dev/null 2>&1
for i in $(seq 1 10); do one "RUN$i"; done                       # 10 new, one after another
for g in 0 1; do                                                  # 10 new, two groups of 5 at once
  for k in 1 2 3 4 5; do one "RUN$((10 + g*5 + k))" & done; wait
done
grep -h '"kind":"tool.before.start"' .opencode/plugins/.s22-log.jsonl \
  | python3 -c 'import sys,json; s=[json.loads(l)["sessionID"] for l in sys.stdin]; print("\n".join(dict.fromkeys(s)))' \
  | head -3 > "$OUT/resume-ids.txt"
opencode service stop >/dev/null 2>&1                             # restart, so the plugin forgets every session
n=21
while read -r sid; do
  timeout 300 opencode run --model "$MODEL" --session "$sid" "$(prompt "RUN$n")" > "$OUT/run-RUN$n.txt" 2>&1
  n=$((n + 1))
done < "$OUT/resume-ids.txt"
opencode service stop >/dev/null 2>&1
opencode --version > "$OUT/opencode-version.txt" 2>&1
echo "done"
