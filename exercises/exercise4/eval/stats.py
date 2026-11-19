"""Is a question stable, and did it really change between two runs?

The model doesn't give the same answer twice, so a question can pass one attempt
and fail the next without anyone touching the agent. These helpers tell a clear
change apart from a question that wobbles.
"""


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
