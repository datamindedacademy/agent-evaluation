"""Settings, read from environment variables or a .env file in the repo root.

The agent talks to any OpenAI-compatible endpoint. OpenRouter is the default;
see .env.example for the variables.
"""

import os
from pathlib import Path

from dotenv import load_dotenv

LAB_DIR = Path(__file__).resolve().parent.parent
WORLD_DIR = Path(__file__).resolve().parent / "world"
DB_PATH = WORLD_DIR / "frituur.db"
DOCS_DIR = WORLD_DIR / "docs"
RUNS_DIR = LAB_DIR / "runs"

load_dotenv(LAB_DIR / ".env")

BASE_URL = os.getenv("LLM_BASE_URL", "https://openrouter.ai/api/v1")
API_KEY = os.getenv("LLM_API_KEY") or os.getenv("OPENROUTER_API_KEY", "")
MODEL = os.getenv("LLM_MODEL", "qwen/qwen3-32b")
# OpenRouter only: always use this provider for the model, so every run gets the
# same context window and behaviour. Empty means OpenRouter picks per call.
PROVIDER = os.getenv("LLM_PROVIDER", "deepinfra").strip()
MAX_STEPS = int(os.getenv("AGENT_MAX_STEPS", "10"))
MAX_TOKENS = int(os.getenv("AGENT_MAX_TOKENS", "4000"))  # per model call

TRACING = os.getenv("TRACING", "on").lower() not in ("off", "0", "false")
PHOENIX_URL = os.getenv("PHOENIX_URL", "http://localhost:6006").rstrip("/")
PHOENIX_PROJECT = os.getenv("PHOENIX_PROJECT", "frituur")
