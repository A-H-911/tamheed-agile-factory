#!/usr/bin/env bash
# R8 for S4 (D-253 E2). Usage: lima-s4.sh create|check|stop
# create: makes the throwaway VM taf-s4-linux from lima-s4.yaml, installs both hosts at the pinned
#         versions inside it, copies the S4 scripts in, checks that both hosts start, then stops it.
# The VM has no host mounts. Delete it with `limactl delete taf-s4-linux` after the S4 session.
set -euo pipefail
VM=taf-s4-linux
CC_VERSION=2.1.332   # pinned Claude Code (same as R1)
OC_VERSION=2.4.3     # pinned OpenCode (same as R1 and S22)
HERE="$(cd "$(dirname "$0")" && pwd)"
in_vm() { limactl shell --workdir /tmp "$VM" bash -lc "$1"; }

check() {
  in_vm 'export PATH="$HOME/.local/bin:$HOME/.opencode/bin:$PATH"
    echo "claude: $(claude --version)"; echo "opencode: $(opencode --version)"
    claude auth status | grep -E "\"loggedIn\"" || true
    W=/tmp/s4-startcheck; export XDG_CONFIG_HOME=$W/c XDG_DATA_HOME=$W/d XDG_STATE_HOME=$W/s XDG_CACHE_HOME=$W/k
    mkdir -p $W/proj && cd $W/proj && opencode service set port 47314 >/dev/null
    opencode service start >/dev/null && opencode api GET /api/session >/dev/null && echo "opencode service: starts"
    opencode service stop >/dev/null; rm -rf $W'
}

sync() { in_vm 'rm -rf ~/s4 && mkdir -p ~/s4'; for f in "$HERE"/*; do limactl copy "$f" "$VM:~/s4/"; done; }

case "${1:?create|sync|check|stop}" in
  create)
    df -g "$HOME" | awk 'NR==2 && $4 < 15 {print "need at least 15 GB free on the host disk"; exit 1}'
    trap 'limactl stop "$VM" >/dev/null 2>&1' EXIT   # never leave the VM running, also after a failure
    limactl create --tty=false --mount-none --name "$VM" "$HERE/lima-s4.yaml"
    limactl start --timeout 30m "$VM"
    in_vm "curl -fsSL https://claude.ai/install.sh | bash -s $CC_VERSION"
    in_vm "curl -fsSL https://opencode.ai/v2/install | bash -s -- --version $OC_VERSION"
    in_vm 'grep -q opencode/bin ~/.bashrc || printf "export PATH=\$HOME/.local/bin:\$HOME/.opencode/bin:\$PATH\nexport DISABLE_AUTOUPDATER=1\n" >> ~/.bashrc'
    sync
    check
    ;;
  sync) sync ;;   # the VM must be running: limactl start taf-s4-linux
  check) check ;;
  stop) limactl stop "$VM" ;;
  *) echo "usage: $0 create|sync|check|stop" >&2; exit 2 ;;
esac
