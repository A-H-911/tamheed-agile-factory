#!/usr/bin/env bash
# S8 runner (D-253). Usage: run-s8.sh <work-dir>
# Makes a throwaway venv with mcp 2.3.0, starts the stand-in server on loopback, runs the contract suite in both
# protocol forms against its one endpoint, stops the server, and applies the pass test.
set -u
W="${1:?work dir}"; HERE="$(cd "$(dirname "$0")" && pwd)"; OUT="$W/out"; PORT=9931
mkdir -p "$OUT"; : > "$OUT/wire.jsonl"
[ -x "$W/.venv/bin/python" ] || uv venv -q --python 3.13 "$W/.venv"
uv pip install -q --python "$W/.venv/bin/python" "mcp==2.3.0" uvicorn
PY="$W/.venv/bin/python"
"$PY" -I "$HERE/s8-server.py" "$PORT" "$OUT/wire.jsonl" > "$OUT/server.log" 2>&1 &
srv=$!
sleep 3
timeout 120 "$PY" -I "$HERE/contract-s8.py" "http://127.0.0.1:$PORT/mcp" "$OUT/contract.json" > "$OUT/contract.log" 2>&1
kill "$srv"; wait "$srv" 2>/dev/null
python3 "$HERE/analyze-s8.py" "$OUT"
