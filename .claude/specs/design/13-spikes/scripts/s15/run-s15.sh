#!/usr/bin/env bash
# S15 runner (D-253). Usage: run-s15.sh <work-dir> [docker-desktop|colima|linux]...
# Runs run-cell.sh once per runtime cell, one after another. Never switches the current Docker context:
# each cell names its daemon through the environment. Needs about 10 GB of free disk per VM cell.
# Run on 2026-12-05: docker-desktop only. The colima and linux arms did not run (host disk full).
set -u
W="${1:?work dir}"; shift
HERE="$(cd "$(dirname "$0")" && pwd)"
[ $# -eq 0 ] && set -- docker-desktop colima linux
for cell in "$@"; do
  case "$cell" in
    docker-desktop)
      env -u DOCKER_HOST DOCKER_CONTEXT=desktop-linux "$HERE/run-cell.sh" "$W/dd" docker-desktop ;;
    colima)  # the throwaway work folder must be mounted, /private/tmp is not mounted by default
      colima start taf-s15 --activate=false --cpus 4 --memory 6 --mount "$W:w" || exit 1
      env -u DOCKER_CONTEXT DOCKER_HOST="unix://$HOME/.colima/taf-s15/docker.sock" "$HERE/run-cell.sh" "$W/colima" colima
      colima delete taf-s15 -f ;;
    linux)  # Docker Engine inside the VM; Compose runs inside the VM, not against a forwarded socket
      limactl start --name=taf-s15-linux --tty=false --cpus=4 --memory=6 --mount-none template:docker-rootful || exit 1
      limactl copy "$HERE/compose.yaml" "$HERE/server.py" "$HERE/run-cell.sh" taf-s15-linux:/tmp/
      limactl shell taf-s15-linux sudo bash /tmp/run-cell.sh /tmp/s15w linux-engine
      mkdir -p "$W/linux"; limactl copy -r taf-s15-linux:/tmp/s15w/out "$W/linux/"
      limactl delete -f taf-s15-linux ;;
  esac
done
