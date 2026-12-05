#!/usr/bin/env bash
# S15 cell runner and verdict (D-253). Usage: run-cell.sh <work-dir> <cell-name>
# Runs the stand-in stack on whatever Docker the caller points at (DOCKER_HOST or DOCKER_CONTEXT in the
# environment, never a context switch) and applies the fixed S15 pass test, checks (1) to (5).
# Secrets are generated into <work-dir>/stack/.env at run time and never printed.
set -u
W="${1:?work dir}"; CELL="${2:?cell name}"
HERE="$(cd "$(dirname "$0")" && pwd)"
ST="$W/stack"; OUT="$W/out"; export S15_BIND="$W/bind"
mkdir -p "$ST" "$OUT" "$S15_BIND"
cp "$HERE/compose.yaml" "$HERE/server.py" "$ST/"
umask 077
{ echo "APP_DB_PASSWORD=$(openssl rand -hex 16)"; echo "KC_DB_PASSWORD=$(openssl rand -hex 16)"
  echo "KC_ADMIN_PASSWORD=$(openssl rand -hex 16)"; } > "$ST/.env"
KC_ADMIN_PASSWORD="$(sed -n 's/^KC_ADMIN_PASSWORD=//p' "$ST/.env")"
LOG="$OUT/$CELL.log"; : > "$LOG"
dc() { docker compose -f "$ST/compose.yaml" --env-file "$ST/.env" "$@"; }
FAILS=0
check() { if [ "$2" = ok ]; then echo "CHECK $1 ok $3" | tee -a "$LOG"; else echo "CHECK $1 FAIL $3" | tee -a "$LOG"; FAILS=$((FAILS + 1)); fi; }
code() { curl -s -o /dev/null -w '%{http_code}' "$@"; }
token() {
  curl -s -d grant_type=password -d client_id=admin-cli -d username=admin --data-urlencode "password=$KC_ADMIN_PASSWORD" \
    http://127.0.0.1:18081/realms/master/protocol/openid-connect/token | sed -n 's/.*"access_token":"\([^"]*\)".*/\1/p'
}
healthy4() { [ "$(dc ps --format '{{.Service}} {{.Health}}' | grep -c ' healthy$')" = 4 ]; }

{ echo "cell: $CELL"; docker version --format 'engine {{.Server.Version}} ({{.Server.Os}}/{{.Server.Arch}}), client {{.Client.Version}}'
  docker info --format 'os {{.OperatingSystem}}, kernel {{.KernelVersion}}, cpus {{.NCPU}}, mem {{.MemTotal}}'
  docker compose version; } > "$OUT/$CELL-versions.txt" 2>&1

# (1) up --wait within 15 minutes, four services healthy
t0=$(date +%s); dc up -d --build --wait --wait-timeout 900 >> "$LOG" 2>&1; rc=$?; t1=$(date +%s)
[ $rc = 0 ] && healthy4 && r=ok || r=fail
check 1 $r "up --wait exit $rc in $((t1 - t0)) s; $(dc ps --format '{{.Service}}={{.Health}}' | tr '\n' ' ')"

# (2) server health reports a database row; Keycloak readiness 200
h=$(curl -s http://127.0.0.1:18080/health); kr=$(code http://127.0.0.1:18082/health/ready)
echo "$h" | grep -q '"seed": "seed"' && [ "$kr" = 200 ] && r=ok || r=fail
check 2 $r "server health '$h'; keycloak ready $kr"

# (3) a row and a realm survive down then up --wait
w=$(code -X POST "http://127.0.0.1:18080/write?v=persist1")
T=$(token); rc_realm=$(code -X POST -H "Authorization: Bearer $T" -H 'Content-Type: application/json' \
  -d '{"realm":"s15probe","enabled":true}' http://127.0.0.1:18081/admin/realms)
for s in server keycloak db kc-db; do  # record the image each service ran
  echo "image $s $(docker image inspect --format '{{index .RepoTags 0}} {{.Id}} {{if .RepoDigests}}{{index .RepoDigests 0}}{{end}}' "$(dc images -q $s)")" >> "$OUT/$CELL-versions.txt"
done
dc down >> "$LOG" 2>&1
t0=$(date +%s); dc up -d --wait --wait-timeout 900 >> "$LOG" 2>&1; rc=$?; t1=$(date +%s)
rows=$(curl -s http://127.0.0.1:18080/rows); T=$(token)
rg=$(code -H "Authorization: Bearer $T" http://127.0.0.1:18081/admin/realms/s15probe)
[ "$w" = 200 ] && [ "$rc_realm" = 201 ] && [ $rc = 0 ] && echo "$rows" | grep -q persist1 && [ "$rg" = 200 ] && r=ok || r=fail
check 3 $r "write $w, realm create $rc_realm, second up exit $rc in $((t1 - t0)) s, rows '$rows', realm read $rg"

# (4) the server's file is in the throwaway folder
[ "$(cat "$S15_BIND/persist1.txt" 2>/dev/null)" = persist1 ] && r=ok || r=fail
check 4 $r "bind file: $(ls "$S15_BIND" | tr '\n' ' ')"

# (5) down -v removes containers and volumes
dc down -v >> "$LOG" 2>&1
nc=$(docker ps -aq --filter label=com.docker.compose.project=taf-s15 | wc -l | tr -d ' ')
nv=$(docker volume ls -q --filter label=com.docker.compose.project=taf-s15 | wc -l | tr -d ' ')
[ "$nc" = 0 ] && [ "$nv" = 0 ] && r=ok || r=fail
check 5 $r "after down -v: $nc containers, $nv volumes"

[ $FAILS = 0 ] && echo "CELL $CELL PASS (5 of 5)" | tee -a "$LOG" || echo "CELL $CELL FAIL ($((5 - FAILS)) of 5)" | tee -a "$LOG"
