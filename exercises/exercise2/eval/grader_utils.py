"""Text helpers for the graders in graders.py: reading numbers and words from
an answer. You don't need to read this file to write a grader."""

import re


def normalise(text: str) -> str:
    """Lower case, straight apostrophes, single spaces."""
    text = text.lower().replace("’", "'").replace("‘", "'")
    return re.sub(r"\s+", " ", text)


def mentions(text: str, value: str) -> bool:
    """Does the (normalised) text mention value? 'soy|soya' means either word is fine."""
    return any(alternative in text for alternative in value.lower().split("|"))


def remove_mentions(text: str, values: list[str]) -> str:
    """The text without any of the values, so 'curry ketchup' no longer counts as 'ketchup'."""
    for value in values:
        for alternative in value.lower().split("|"):
            text = text.replace(alternative, " ")
    return text


def numbers(text: str) -> list[float]:
    """Every number in the text, read both the English way (1,302.70) and the
    Belgian way (1.302,70). Too lenient rather than too strict."""
    found = []
    for token in re.findall(r"\d[\d.,]*\d|\d", text):
        readings = {token.replace(",", ""), token.replace(".", "").replace(",", ".")}
        for reading in readings:
            try:
                found.append(float(reading))
            except ValueError:
                pass
    return found
