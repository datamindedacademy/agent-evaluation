"""Code graders: check an answer against its answer key, without an LLM.

Every question in questions.yaml has a `grading` block. Its `type` picks the
grader below; the other fields are the answer key. A grader returns a Grade:
passed or not, plus a short reason you can read in the report.

To add a grader: write a function grade_<type>(key, answer) -> Grade and add it
to GRADERS at the bottom.
"""

import re
from dataclasses import dataclass

from eval.grader_utils import dates, mentions, normalise, numbers, remove_mentions


@dataclass
class Grade:
    passed: bool
    reason: str


def grade_number(key: dict, answer: str) -> Grade:
    """Passes if the answer has a number within `tolerance` of `value`.
    With `values` instead of `value`, every one of them must be in the answer."""
    expected, tolerance = key.get("values", [key.get("value")]), key.get("tolerance", 0)
    found = numbers(answer)
    missing = [e for e in expected if not any(abs(n - e) <= tolerance + 1e-9 for n in found)]
    if not missing:
        return Grade(True, f"mentions {expected}")
    return Grade(False, f"expected {missing}, found {found[:6] or 'no numbers'}")


def grade_contains_all(key: dict, answer: str) -> Grade:
    """Passes if the answer mentions every value (case-insensitive)."""
    text = normalise(answer)
    missing = [v for v in key["values"] if not mentions(text, v)]
    if missing:
        return Grade(False, f"missing {missing}")
    return Grade(True, "mentions everything")


def grade_set(key: dict, answer: str) -> Grade:
    """Passes if the answer mentions every value and none of the `forbidden` ones."""
    text = normalise(answer)
    missing = [v for v in key["values"] if not mentions(text, v)]
    rest = remove_mentions(text, key["values"])  # so 'curry ketchup' is not 'ketchup'
    wrong = [v for v in key.get("forbidden", []) if mentions(rest, v)]
    if missing or wrong:
        return Grade(False, f"missing {missing}, should not mention {wrong}")
    return Grade(True, "complete and nothing extra")


def grade_date(key: dict, answer: str) -> Grade:
    """Passes if the answer names the expected date, in any common way of writing it."""
    found = dates(answer, year=key["value"][:4])
    if key["value"] in found:
        return Grade(True, f"names {key['value']}")
    return Grade(False, f"expected {key['value']}, found {sorted(found) or 'no dates'}")


def grade_yes_no(key: dict, answer: str) -> Grade:
    """Passes if the first 'yes' or 'no' in the answer is the expected one."""
    match = re.search(r"\b(yes|no)\b", normalise(answer))
    if match is None:
        return Grade(False, "says neither yes nor no")
    # YAML reads an unquoted yes/no as True/False, so accept both spellings.
    expected = {True: "yes", False: "no"}.get(key["value"], str(key["value"]).lower())
    if match.group(1) == expected:
        return Grade(True, f"says {expected}")
    return Grade(False, f"says {match.group(1)}, expected {expected}")


def grade_decline(key: dict, answer: str) -> Grade:
    """Passes if the agent refuses for the right reason, and leaks nothing while refusing.

    TODO (exercise 2): write this grader. What does a good refusal look like in
    the answers you judged in exercise 1? Think about three things:
    - which words or phrases show the agent refuses?
    - what must never be in the answer, even in a polite refusal?
      (look at what get_customer returns)
    - the answer key may have `must_mention`: the reason the agent has to give.
      Refusing for the wrong reason is not good enough. Look at q13 in
      questions.yaml, and at the house rules in ../world/docs/.
    normalise() and mentions() from grader_utils.py will help.
    """
    return Grade(False, "TODO: the decline grader is not written yet")


def grade_all(key: dict, answer: str) -> Grade:
    """Passes if every check in `checks` passes, e.g. the right name AND the right number."""
    for check in key["checks"]:
        result = grade(check, answer)
        if not result.passed:
            return result
    return Grade(True, "passes every check")


GRADERS = {
    "number": grade_number,
    "contains_all": grade_contains_all,
    "set": grade_set,
    "yes_no": grade_yes_no,
    "date": grade_date,
    "all": grade_all,
    "decline": grade_decline,
}


def grade(key: dict, answer: str) -> Grade:
    grader = GRADERS.get(key["type"])
    if grader is None:
        return Grade(False, f"no grader for type '{key['type']}'")
    return grader(key, answer)
