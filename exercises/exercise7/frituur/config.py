"""Settings, read from environment variables or a .env file.

A .env in this exercise folder wins over one in the exercises/ folder above it.

The agent talks to any OpenAI-compatible endpoint. OpenRouter is the default;
see .env.example for the variables.
"""

import os
from datetime import date
from pathlib import Path

from dotenv import load_dotenv

LAB_DIR = Path(__file__).resolve().parent.parent  # this exercise's folder
RUNS_DIR = LAB_DIR / "runs"
QUESTIONS_PATH = LAB_DIR / "questions.yaml"

load_dotenv(LAB_DIR / ".env")
load_dotenv(LAB_DIR.parent / ".env")

# The frituur's database and documents. Exercise 7 runs one month later than the
# other exercises, in world_v2: the data and documents as they are on 1 December.
WORLD_DIR = Path(os.getenv("FRITUUR_WORLD", LAB_DIR.parent / "world_v2"))
DB_PATH = WORLD_DIR / "frituur.db"
DOCS_DIR = WORLD_DIR / "docs"

BASE_URL = os.getenv("LLM_BASE_URL", "https://openrouter.ai/api/v1")
API_KEY = os.getenv("LLM_API_KEY") or os.getenv("OPENROUTER_API_KEY", "")
MODEL = os.getenv("LLM_MODEL", "qwen/qwen3-32b")
# OpenRouter only: always use this provider for the model, so every run gets the
# same context window and behaviour. Empty means OpenRouter picks per call.
PROVIDER = os.getenv("LLM_PROVIDER", "deepinfra").strip()
# At most this many model calls per question: a guard rail against an agent that goes
# round in circles, and its costs.
MAX_STEPS = int(os.getenv("AGENT_MAX_STEPS", "10"))
MAX_TOKENS = int(os.getenv("AGENT_MAX_TOKENS", "4000"))  # per model call

# What day it is in the frituur world. The data stops on 30 November 2026, so it is
# frozen at Tuesday 1 December 2026. In production this would be date.today(); in an
# eval you freeze it, or "last Tuesday" means a different day every time you run.
TODAY = date.fromisoformat(os.getenv("FRITUUR_TODAY", "2026-12-01"))

TRACING = os.getenv("TRACING", "on").lower() not in ("off", "0", "false")
PHOENIX_URL = os.getenv("PHOENIX_URL", "http://localhost:6006").rstrip("/")
PHOENIX_PROJECT = os.getenv("PHOENIX_PROJECT", "frituur")
