#!/usr/bin/env bash
# Runs every time the codespace starts, also after it was stopped. Starts Phoenix in the
# background so every question the agent answers becomes a trace at http://localhost:6006.
# Phoenix keeps its data in ~/.phoenix, so traces survive a restart.
cd "$(dirname "$0")/../exercises/exercise1" || exit 0

if curl -fs -o /dev/null http://localhost:6006; then
  echo "Phoenix is already running."
  exit 0
fi
if [ ! -x .venv/bin/phoenix ]; then
  echo "Phoenix isn't installed yet (exercise1 has no .venv); start it with: uv run phoenix serve"
  exit 0
fi
# setsid: the process must outlive the shell that runs postStartCommand.
setsid nohup .venv/bin/phoenix serve > /tmp/phoenix.log 2>&1 < /dev/null &
echo "Phoenix starting at http://localhost:6006 (log: /tmp/phoenix.log)."
