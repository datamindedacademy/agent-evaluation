#!/usr/bin/env bash
# Runs once, when the codespace is created. Every step runs even if an earlier one fails,
# and the summary at the end names what failed, so one broken exercise doesn't silently
# leave you without a .env or without opencode.
set -u
cd "$(dirname "$0")/.."

failed=()
step() {
  echo "==> $1"
  shift
  "$@" || failed+=("$*")
}

step "root project" uv sync
for d in exercises/exercise*/; do
  step "${d%/}" uv sync --directory "$d"
done
step "exercises/.env" cp -n exercises/.env.example exercises/.env
step "opencode" bash -c "curl -fsSL https://opencode.ai/v2/install | bash"

if [ ${#failed[@]} -gt 0 ]; then
  echo
  echo "These setup steps failed; rerun them by hand:"
  printf '  %s\n' "${failed[@]}"
  exit 1
fi
echo "Setup done."
