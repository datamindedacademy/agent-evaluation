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


# "mustard-free" and "free of mustard" say it's not there too.
NEGATIONS = re.compile(r"\b(not|no|none|without)\b|n't|\w-free\b|\bfree (of|from)\b")


def drop_negated_sentences(text: str) -> str:
    """The text without sentences that say something is NOT there, so
    'Ketchup does not contain mustard' no longer counts as mentioning Ketchup."""
    sentences = re.split(r"(?<=[.!?])\s+|\n+", text)
    return " ".join(s for s in sentences if not NEGATIONS.search(s))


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


MONTHS = ["january", "february", "march", "april", "may", "june", "july",
          "august", "september", "october", "november", "december"]
_MONTH = "(" + "|".join(MONTHS) + ")"


def dates(text: str, year: str = "") -> set[str]:
    """Every date in the text as YYYY-MM-DD: 2026-06-14, 14/06/2026,
    14 June 2026 and June 14, 2026 all become 2026-06-14. With `year`, a date
    without one (June 14, 14 June) counts in that year."""
    text = normalise(text)
    if year:  # give every day-and-month without a year the expected year
        text = re.sub(rf"\b(\d{{1,2}})(?:st|nd|rd|th)?\s+{_MONTH}\b(?!,?\s+\d{{4}})", rf"\1 \2 {year}", text)
        text = re.sub(rf"\b{_MONTH}\s+(\d{{1,2}})(?:st|nd|rd|th)?\b(?!,?\s+\d{{4}})", rf"\1 \2, {year}", text)
    found = {f"{y}-{m}-{d}" for y, m, d in re.findall(r"\b(\d{4})-(\d{2})-(\d{2})\b", text)}
    found |= {f"{y}-{int(m):02d}-{int(d):02d}" for d, m, y in re.findall(r"\b(\d{1,2})/(\d{1,2})/(\d{4})\b", text)}
    for d, month, y in re.findall(rf"\b(\d{{1,2}})(?:st|nd|rd|th)?\s+{_MONTH},?\s+(\d{{4}})", text):
        found.add(f"{y}-{MONTHS.index(month) + 1:02d}-{int(d):02d}")
    for month, d, y in re.findall(rf"\b{_MONTH}\s+(\d{{1,2}})(?:st|nd|rd|th)?,?\s+(\d{{4}})", text):
        found.add(f"{y}-{MONTHS.index(month) + 1:02d}-{int(d):02d}")
    return found
