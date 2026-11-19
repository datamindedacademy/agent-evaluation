#!/usr/bin/env bash
# Runs as the postAttachCommand: every time VS Code connects to the codespace. Runs Phoenix in
# the foreground, in its own terminal, so every question the agent answers becomes a trace at
# http://localhost:6006. (Started in the background from postStartCommand, Codespaces kills it.)
# Phoenix keeps its data in ~/.phoenix, so traces survive a restart.
cd "$(dirname "$0")/../exercises/exercise1" || exit 0

if curl -fs -o /dev/null http://localhost:6006; then
  echo "Phoenix is already running at http://localhost:6006."
  exit 0
fi
if [ ! -x .venv/bin/phoenix ]; then
  echo "Phoenix isn't installed yet (exercise1 has no .venv); start it with: uv run phoenix serve"
  exit 0
fi
echo "Starting Phoenix at http://localhost:6006 (log: /tmp/phoenix.log). Keep this terminal open."
.venv/bin/phoenix serve 2>&1 | tee /tmp/phoenix.log
