"""How sure can you be about a score, and is a difference between two runs real?

Fifteen questions is a small sample. If one answer flips, the pass rate moves by
about 7 points, and the model flips answers without anyone touching the agent.
So every score comes with a range, and every difference with a verdict: real,
or not distinguishable from luck.

The range comes from the bootstrap: draw the questions again, with replacement,
a few thousand times, and look at how much the score moves. If your questions
were a slightly different handful of the same kind, the score would land
somewhere in that range. It's the "± 3%" of an election poll.
"""

import random

SAMPLES = 2000
SEED = 20261112  # fixed, so the same runs always give the same range


def _ratio(rows: list[dict]) -> float:
    graded = sum(r["graded"] for r in rows)
    return sum(r["passes"] for r in rows) / graded if graded else 0.0


def _interval(values: list[float]) -> tuple[float, float]:
    values = sorted(values)
    return values[int(0.025 * len(values))], values[int(0.975 * len(values)) - 1]


def pass_rate_range(rows: list[dict]) -> tuple[float, float] | None:
    """The 95% range of the pass rate, resampling questions. `rows` come from per_question()."""
    rows = [r for r in rows if r["graded"]]
    if not rows:
        return None
    rng = random.Random(SEED)
    return _interval([_ratio(rng.choices(rows, k=len(rows))) for _ in range(SAMPLES)])


def difference_range(before: dict[str, dict], after: dict[str, dict]) -> tuple[float, float, float] | None:
    """The difference in pass rate (after - before) on the questions both runs graded,
    with its 95% range. Paired: the same question is drawn for both runs."""
    shared = [q for q in before if q in after and before[q]["graded"] and after[q]["graded"]]
    if not shared:
        return None
    diff = _ratio([after[q] for q in shared]) - _ratio([before[q] for q in shared])
    rng = random.Random(SEED)
    samples = []
    for _ in range(SAMPLES):
        pick = rng.choices(shared, k=len(shared))
        samples.append(_ratio([after[q] for q in pick]) - _ratio([before[q] for q in pick]))
    low, high = _interval(samples)
    return diff, low, high


def verdict(diff_range: tuple[float, float, float] | None) -> str:
    """Plain words for a difference and its range."""
    if diff_range is None:
        return "no questions in common, nothing to compare"
    diff, low, high = diff_range
    if low > 0:
        return "better, and more than noise"
    if high < 0:
        return "worse, and more than noise"
    return "can't tell this from noise: run more repeats, or add questions"


def question_change(before: dict | None, after: dict | None) -> str:
    """How one question changed between two runs.

    better / worse: it went from passing every attempt to failing every attempt, or back,
    with at least two attempts on both sides. That's a clear flip.
    better? / worse?: the pass rate moved, but at least one run is mixed (or had one
    attempt). The question wobbles, so this can be noise.
    "": no change, or nothing to compare.
    """
    if not before or not after or before["rate"] is None or after["rate"] is None:
        return ""
    if before["rate"] == after["rate"]:
        return ""
    direction = "better" if after["rate"] > before["rate"] else "worse"
    clear = (
        before["graded"] >= 2
        and after["graded"] >= 2
        and before["rate"] in (0.0, 1.0)
        and after["rate"] in (0.0, 1.0)
    )
    return direction if clear else f"{direction}?"


def flaky(row: dict) -> bool:
    """A question that both passed and failed in the same run."""
    return 0 < row["passes"] < row["graded"]
