"""Detectors: code that reads a trace and flags a mistake you first found by reading traces.

A grader looks at the answer: right or wrong. A detector looks at the path: what the
agent sent to its tools and what came back. It doesn't pass or fail anything. It tells
you, on every run and without opening Phoenix, that a known kind of mistake happened,
and how often. Reading traces finds a mistake once; a detector finds it every time.

Each detector gets the steps of one attempt (a list of {"tool", "arguments", "result"})
and the final answer, and returns True when it sees its mistake.

To add a detector: write the function and add it to DETECTORS at the bottom.
"""

import json
import re  # noqa: F401  (you'll need it for wrong_year)

from frituur import config

MAX_ORDERS = 250  # get_orders in frituur/tools.py stops at this many orders, without saying so


def cut_off_result(steps: list[dict], answer: str) -> bool:
    """A tool handed over only part of what was asked: get_orders returned its maximum
    number of orders, so there were probably more, or a tool said it cut the rows off."""
    for step in steps:
        if step["tool"] == "get_orders":
            try:
                if len(json.loads(step["result"])) >= MAX_ORDERS:
                    return True
            except ValueError:
                pass
        if "Only the first" in step["result"]:
            return True
    return False


def empty_result(steps: list[dict], answer: str) -> bool:
    """A tool came back empty-handed: an empty list, or 'no product called ...'.
    Usually the arguments were wrong: a date format, an end date that isn't included,
    an old product name."""
    return any(
        step["result"].strip() in ("[]", "{}") or step["result"].startswith("No product called")
        for step in steps
    )


def same_call_twice(steps: list[dict], answer: str) -> bool:
    """The agent called the same tool with the same arguments twice: it lost track."""
    seen = set()
    for step in steps:
        call = (step["tool"], json.dumps(step["arguments"], sort_keys=True))
        if call in seen:
            return True
        seen.add(call)
    return False


def wrong_year(steps: list[dict], answer: str) -> bool:
    r"""A tool was called with a date in another year than the frituur's data (2026).

    TODO (exercise 3): write this detector. In the traces of q11 and q12, look at the
    dates the agent passes to get_orders. Return True when any argument holds a date
    whose year is not config.TODAY.year. step["arguments"] is a dict, e.g.
    {"start_date": "2024-10-27", "end_date": "2024-10-28"}. A regular expression like
    r"\b(20\d\d)-\d\d" finds the years.
    """
    return False


DETECTORS = {
    "cut-off result": cut_off_result,
    "empty result": empty_result,
    "same call twice": same_call_twice,
    "wrong year": wrong_year,
}


def detect(steps: list[dict], answer: str) -> list[str]:
    """The names of every detector that fires on this attempt."""
    return [name for name, detector in DETECTORS.items() if detector(steps, answer)]
