#!/usr/bin/env bash
# S7 runner (D-253). Usage: run-s7.sh <work-dir> <tck-dir>
# <tck-dir> is a clone of github.com/a2aproject/a2a-tck at commit 5e6f37c with its own Python 3.15 venv in .venv
# (uv venv --python 3.15 .venv; uv pip install -e .). The runner makes its own SDK venv under <work-dir>.
# Run 1: the TCK's generated a2a-python SUT with the S7 card patch. Run 2: the same plus the SDK's own
# validate_input_modes option. Then the task-type probe. Everything binds to loopback.
set -u
W="${1:?work dir}"; TCK="${2:?tck dir}"
HERE="$(cd "$(dirname "$0")" && pwd)"
OUT="$W/out"; mkdir -p "$OUT"
[ -x "$W/sdkvenv/bin/python" ] || uv venv -q --python 3.13 "$W/sdkvenv"
uv pip install -q --python "$W/sdkvenv/bin/python" "a2a-sdk[http-server,grpc,sqlite]==1.4.0" packaging "starlette>=1.1.0" uvicorn httpx
PY="$W/sdkvenv/bin/python"
"$PY" -c 'from importlib.metadata import version as v; assert v("a2a-sdk") == "1.4.0", v("a2a-sdk")' || exit 1
git -C "$TCK" rev-parse --short HEAD > "$OUT/tck-commit.txt"

for run in 1 2; do
  port=$((9990 + run))
  rm -rf "$W/sut$run"
  (cd "$TCK" && A2A_PYTHON_SDK_VERSION=1.4.0 .venv/bin/python -m codegen.generator --target a2a-python --output "$W/sut$run" >/dev/null)
  flag=""; [ "$run" = 2 ] && flag="--validate-input-modes"
  python3 "$HERE/patch-sut.py" "$W/sut$run/sut_agent.py" $flag || exit 1
  (cd "$W/sut$run" && SUT_HOST="localhost:$port" GRPC_PORT=$((port + 100)) exec "$PY" -I sut_agent.py > "$OUT/sut$run.log" 2>&1) &
  sut=$!
  for _ in $(seq 1 50); do curl -sf "localhost:$port/.well-known/agent-card.json" >/dev/null && break; sleep 0.2; done
  rm -rf "$TCK/reports"
  (cd "$TCK" && timeout 900 .venv/bin/python run_tck.py --sut-host "http://localhost:$port" --transport jsonrpc > "$OUT/tck-run$run.log" 2>&1)
  cp "$TCK/reports/compatibility.json" "$OUT/run$run-compatibility.json"
  kill "$sut"; wait "$sut" 2>/dev/null
done

"$PY" -I "$HERE/probe-s7.py" 9995 "$OUT/probe.json" > "$OUT/probe.log" 2>&1
python3 "$HERE/analyze-s7.py" "$OUT"
