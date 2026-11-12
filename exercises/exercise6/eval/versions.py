"""Every result carries its own label: what exactly produced this run.

A score only means something next to what produced it. If two runs differ in
score and nothing in their versions differs, the difference is noise.
"""

import hashlib
import json
import subprocess

from frituur import config


def _short_hash(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()[:10]


def _files_hash(paths: list) -> str:
    return _short_hash(b"".join(p.read_bytes() for p in sorted(paths)))


def _git_commit() -> str:
    try:
        commit = subprocess.run(
            ["git", "rev-parse", "--short", "HEAD"], cwd=config.LAB_DIR, capture_output=True, text=True, check=True
        ).stdout.strip()
        dirty = subprocess.run(
            ["git", "status", "--porcelain", "--", "."], cwd=config.LAB_DIR, capture_output=True, text=True
        ).stdout.strip()
        return f"{commit}{' + local changes' if dirty else ''}"
    except (OSError, subprocess.CalledProcessError):
        return "unknown"


def versions(questions: list[dict]) -> dict:
    """Model, prompt, tools, code, data, questions and settings of this run."""
    from frituur import agent, tools

    return {
        "model": config.MODEL,
        "provider": config.PROVIDER or "any",
        "prompt": _short_hash(agent.SYSTEM_PROMPT.encode()),
        "tools": _short_hash(json.dumps(tools.TOOLS, sort_keys=True).encode()),
        "agent code": _files_hash(list((config.LAB_DIR / "frituur").glob("*.py"))),
        "eval code": _files_hash(list((config.LAB_DIR / "eval").glob("*.py"))),
        "data": _files_hash([config.DB_PATH, *config.DOCS_DIR.glob("*.md")]),
        "questions": _short_hash(json.dumps(questions, sort_keys=True).encode()),
        "settings": f"steps {config.MAX_STEPS}, max tokens {config.MAX_TOKENS}, "
        f"budget {config.MAX_INPUT_TOKENS}, today {config.TODAY}",
        "git commit": _git_commit(),
    }
