"""Run every question a few times, grade every answer with code, report.

Every attempt ends as one of three outcomes:
- pass:  the grader accepts the answer
- fail:  the grader rejects it, or the agent itself broke (too many steps,
         token budget used up, prompt too long for the model)
- error: something outside the agent went wrong (network, rate limit, the
         provider being down). Errors are not counted as fails: they say
         nothing about the agent, only about the room it ran in.
"""

import json
from collections.abc import Callable
from concurrent.futures import ThreadPoolExecutor, as_completed
from dataclasses import asdict
from datetime import datetime
from pathlib import Path

import yaml

from eval.annotations import annotate
from eval.graders import grade
from frituur import config, tracing
from frituur.agent import run_agent

# Errors caused by the agent itself (its prompt grew too long), so they count
# as a fail, not as an error.
AGENT_FAULTS = ("context length", "maximum context", "prompt is too long")
CUT_OFF_NOTE = "\n\n(cut off at"  # added by the agent when an answer is cut off


def load_questions(path: Path) -> list[dict]:
    return yaml.safe_load(Path(path).read_text())


def load_run(path: Path) -> dict:
    return json.loads(Path(path).read_text())


def outcome_of(grading: dict, answer: str, error: str | None) -> tuple[str, str]:
    """Turn one answer (or crash) into (outcome, reason): pass, fail or error."""
    if error:
        if any(fault in error.lower() for fault in AGENT_FAULTS):
            return "fail", "prompt too long for the model"
        return "error", error[:200]
    if answer.startswith("(the agent stopped"):
        return "fail", "token budget used up" if "token budget" in answer else "too many steps"
    g = grade(grading, answer.split(CUT_OFF_NOTE)[0])
    return ("pass" if g.passed else "fail"), g.reason


def run_eval(
    questions: list[dict], label: str, repeats: int, parallel: int, on_done: Callable[[dict], None] | None = None
) -> dict:
    """Ask every question `repeats` times, grade every answer, save the run."""
    started = datetime.now()
    run_id = f"{started:%Y%m%d-%H%M%S}-eval-{label}"
    jobs = [(q, attempt) for q in questions for attempt in range(1, repeats + 1)]
    attempts = []
    with ThreadPoolExecutor(max_workers=parallel) as pool:
        futures = {
            pool.submit(
                run_agent,
                q["question"],
                metadata={"run_label": label, "question_id": q["id"], "attempt": attempt},
                session_id=run_id,
            ): (q, attempt)
            for q, attempt in jobs
        }
        for future in as_completed(futures):
            q, attempt = futures[future]
            result = future.result()
            outcome, reason = outcome_of(q["grading"], result.answer, result.error)
            item = {"id": q["id"], "attempt": attempt, "outcome": outcome, "reason": reason, **asdict(result)}
            attempts.append(item)
            if on_done:
                on_done(item)
    run_seconds = round((datetime.now() - started).total_seconds(), 1)
    attempts.sort(key=lambda a: (a["id"], a["attempt"]))
    run = {
        "label": label,
        "model": config.MODEL,
        "provider": config.PROVIDER,
        "repeats": repeats,
        "started_at": started.isoformat(timespec="seconds"),
        "run_seconds": run_seconds,
        "phoenix_session": tracing.session_url(run_id) if any(a["trace_id"] for a in attempts) else None,
        "questions": {q["id"]: q["question"] for q in questions},
        "attempts": attempts,
    }
    run["summary"] = summarise(run)
    config.RUNS_DIR.mkdir(exist_ok=True)
    path = config.RUNS_DIR / f"{run_id}.json"
    run["path"] = str(path)
    path.write_text(json.dumps(run, indent=2, ensure_ascii=False))
    # Saved first: a Phoenix problem must never cost you the run.
    try:
        annotate(attempts)
    except Exception as exc:
        run["phoenix_warning"] = f"Could not attach the grades to the traces in Phoenix: {exc}"
    return run


def per_question(run: dict) -> dict[str, dict]:
    """For every question: its outcomes in attempt order, its pass counts and pass rate."""
    table: dict[str, dict] = {}
    for a in run["attempts"]:
        row = table.setdefault(a["id"], {"outcomes": [], "reasons": []})
        row["outcomes"].append(a["outcome"])
        if a["outcome"] != "pass":
            row["reasons"].append(a["reason"])
    for row in table.values():
        graded = [o for o in row["outcomes"] if o != "error"]
        row["graded"] = len(graded)
        row["passes"] = graded.count("pass")
        row["rate"] = row["passes"] / row["graded"] if row["graded"] else None
    return table


def summarise(run: dict) -> dict:
    """pass rate: share of all graded attempts that passed.
    pass@k: share of questions that passed at least once in k attempts.
    pass^k: share of questions that passed all k attempts (an error is not a pass)."""
    rows = [r for r in per_question(run).values() if r["graded"]]
    attempts = run["attempts"]
    graded = sum(r["graded"] for r in rows)
    return {
        "questions": len(rows),
        "pass_rate": round(sum(r["passes"] for r in rows) / graded, 3) if graded else None,
        "pass_at_k": round(sum(r["passes"] > 0 for r in rows) / len(rows), 3) if rows else None,
        "pass_hat_k": round(sum(r["passes"] == len(r["outcomes"]) for r in rows) / len(rows), 3) if rows else None,
        "errors": sum(a["outcome"] == "error" for a in attempts),
        "input_tokens": sum(a["input_tokens"] for a in attempts),
        "output_tokens": sum(a["output_tokens"] for a in attempts),
        "seconds": run["run_seconds"],
    }


def latest_eval(skip: int = 0) -> Path:
    runs = sorted(config.RUNS_DIR.glob("*-eval-*.json"))
    if len(runs) <= skip:
        raise SystemExit("Not enough eval runs yet. Start with: uv run eval run --label baseline")
    return runs[-1 - skip]
