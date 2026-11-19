"""An LLM judge for answers that have no exact answer key, like a reply to a customer.

A good judge answers yes or no, one criterion at a time, and says why. The answer
passes only if every criterion gets a yes. The judge is a model too, so check it
against answers you labelled yourself before you trust it: `uv run eval judge-check`.
"""

import json
import os
import re

from openai import OpenAI

from eval.graders import Grade
from frituur import config

# The judge should be a different model than the agent, ideally from another family:
# a model tends to like answers that sound like its own. On OpenRouter the default is
# a Mistral model; on any other endpoint it falls back to the agent's model, so set
# JUDGE_MODEL yourself there.
DEFAULT_JUDGE = "mistralai/mistral-small-3.2-24b-instruct" if "openrouter.ai" in config.BASE_URL else config.MODEL
JUDGE_MODEL = os.getenv("JUDGE_MODEL") or DEFAULT_JUDGE

PROMPT = """You check an answer written by an assistant for a Belgian frituur.

The task the assistant got:
{task}

The answer to check:
<answer>
{answer}
</answer>

Answer each question below with yes or no, and one short sentence why.
Judge only what is in the answer. Return only JSON, in this form:
{{"criteria": [{{"question": "...", "answer": "yes", "why": "..."}}]}}

Questions:
{questions}"""


def _client() -> OpenAI:
    return OpenAI(base_url=config.BASE_URL, api_key=config.API_KEY)


def _routing() -> dict:
    """Pin the OpenRouter provider, like the agent does, but only for the agent's model."""
    if JUDGE_MODEL != config.MODEL or not config.PROVIDER or "openrouter.ai" not in config.BASE_URL:
        return {}
    return {"provider": {"order": [config.PROVIDER], "allow_fallbacks": False}}


def judge(task: str, criteria: list[str], answer: str) -> Grade:
    """Ask the judge model every criterion as a yes/no question."""
    questions = "\n".join(f"{i}. {c}" for i, c in enumerate(criteria, 1))
    response = _client().chat.completions.create(
        model=JUDGE_MODEL,
        messages=[{"role": "user", "content": PROMPT.format(task=task, answer=answer, questions=questions)}],
        temperature=0,
        max_tokens=2000,
        extra_body=_routing(),
    )
    text = (response.choices[0].message.content or "") if response.choices else ""
    match = re.search(r"\{.*\}", text, re.DOTALL)  # models like to wrap JSON in prose or ```
    try:
        verdicts = json.loads(match.group(0))["criteria"] if match else []
    except (ValueError, KeyError):
        verdicts = []
    if len(verdicts) != len(criteria):
        return Grade(False, f"the judge did not answer every criterion: {text[:120]!r}")
    failed = [f"{c} ({v.get('why', '')})" for c, v in zip(criteria, verdicts) if str(v.get("answer")).lower() != "yes"]
    if failed:
        return Grade(False, "judge says no to: " + "; ".join(failed))
    return Grade(True, "judge says yes to every criterion")


def grade_judge(key: dict, answer: str) -> Grade:
    return judge(key["task"], key["criteria"], answer)
