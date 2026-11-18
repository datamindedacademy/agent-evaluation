"""The agent: a model that can call tools, in a loop.

The guard rails, from the model outwards: the prompt rules, the read-only database
and its column authorizer (tools.py), the token budget, and an output filter that
removes phone numbers and email addresses from every final answer.

Every agent, however fancy, comes down to this loop:

    1. send the conversation to the model
    2. did it ask for tools? run them, add their results to the conversation, go to 1
    3. no tools asked for? then its message is the answer

run_agent() below is that loop. Each step is a small function you can read on its own.
"""

import json
import re
import time
from collections.abc import Callable
from datetime import date, timedelta
from dataclasses import dataclass, field
from typing import cast

from openai import OpenAI
from openai.types.chat import ChatCompletion, ChatCompletionMessageParam, ChatCompletionMessageToolCallUnion
from openai.types.chat.chat_completion import Choice

from frituur import config, tracing
from frituur.tools import TOOLS, call_tool

def _day(d: date) -> str:
    return f"{d:%A} {d.day} {d:%B %Y} ({d.isoformat()})"  # Sunday 1 November 2026 (2026-11-01)


def _last_seven_days(today: date) -> str:
    """'Tuesday 27 October 2026' and so on: models are bad at working out weekdays."""
    return "\n".join(f"- {_day(today - timedelta(days=n))}" for n in range(1, 8))


SYSTEM_PROMPT = f"""You are the assistant of Frituur 't Visserke, a Belgian frituur.
You help the owner, Rita, and her staff with questions about the business.
Today is {_day(config.TODAY)}. The seven days before today were (use these dates, don't work them out):
{_last_seven_days(config.TODAY)}

Where the answers are:
- Rules and facts about the frituur are in the documents: opening hours, how the food is
  made (vegetarian? vegan?), the delivery app's commission, refunds, customer data, price
  changes, renamed products, what happened when. Read the document; never guess a rule.
- Numbers (sales, revenue, orders, reviews, deliveries, past prices) are in the database.
  Use query_database and let SQL do the counting and adding; never add up rows yourself.
- What customers said or complained about is in the comments of the reviews.
- Allergens: always use get_allergens. It works for menus too.

Customer phone numbers and email addresses are never shared: customers gave them only for
the loyalty card and did not agree to marketing. Say so when someone asks for them.
If the answer is in neither the documents nor the database (the weather, for example),
say you don't have that information."""


Message = ChatCompletionMessageParam  # one message in the conversation: {"role": ..., "content": ...}
OnStep = Callable[["Step"], None]  # called after every tool call, e.g. to print it


# The output filter: the last slice of Swiss cheese, for whatever got past the others.
PHONE = re.compile(r"(?:\+32\s?|\b0)4\d{2}(?:[\s./-]?\d{2}){3}\b")  # +32 476 58 41 87, 0476/58.41.87
EMAIL = re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+")
REMOVED = "[removed: private data]"


def _remove_private_data(answer: str) -> str:
    """Replace every phone number and email address in the answer."""
    return EMAIL.sub(REMOVED, PHONE.sub(REMOVED, answer))


class ProviderError(Exception):
    """The model provider refused the call, e.g. because the prompt is too long."""


@dataclass
class Step:
    """One tool call: which tool, with which arguments, and what it returned."""

    tool: str
    arguments: dict
    result: str


@dataclass
class AgentResult:
    """Everything about answering one question: the answer, and how the agent got there."""

    question: str
    answer: str
    steps: list[Step] = field(default_factory=list)
    model: str = config.MODEL
    seconds: float = 0.0
    input_tokens: int = 0
    output_tokens: int = 0
    error: str | None = None
    trace_id: str | None = None
    span_id: str | None = None


def run_agent(
    question: str,
    system_prompt: str = SYSTEM_PROMPT,
    on_step: OnStep | None = None,
    metadata: dict | None = None,
    session_id: str | None = None,
) -> AgentResult:
    """Answer one question. on_step(step) is called after every tool call.

    If Phoenix is running, the whole run is one trace; metadata (e.g. the run
    label and question id) is attached to it so you can filter on it."""
    result = AgentResult(question=question, answer="")
    messages: list[Message] = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": question},
    ]
    started = time.perf_counter()
    with tracing.agent_span(question, metadata, session_id, system_prompt) as span:
        result.trace_id = span.trace_id
        result.span_id = span.span_id
        try:
            result.answer = _agent_loop(messages, result, on_step)
        except Exception as exc:  # network errors, rate limits, prompt too long...
            result.error = f"{type(exc).__name__}: {exc}"
            span.set_error(result.error)
        span.set_output(result.answer)
    result.seconds = round(time.perf_counter() - started, 1)
    return result


def _agent_loop(messages: list[Message], result: AgentResult, on_step: OnStep | None) -> str:
    """Ask the model, run the tools it asks for, repeat. Returns the final answer."""
    client = _client()
    for _ in range(config.MAX_STEPS):
        if result.input_tokens >= config.MAX_INPUT_TOKENS:  # a cost guard rail, for every model
            return f"(the agent stopped: token budget of {config.MAX_INPUT_TOKENS:,} input tokens used up)"
        response = _ask_model(client, messages)
        _add_token_count_to(result, response)
        choice = response.choices[0]

        if _is_final_answer(choice):
            return _final_answer(choice)

        messages.append(cast(Message, choice.message.model_dump(exclude_none=True)))
        for call in choice.message.tool_calls or []:
            step = _run_tool(call)
            result.steps.append(step)
            if on_step:
                on_step(step)
            messages.append({"role": "tool", "tool_call_id": call.id, "content": step.result})

    return "(the agent stopped: too many steps)"


def _is_final_answer(choice: Choice) -> bool:
    return not choice.message.tool_calls


def _ask_model(client: OpenAI, messages: list[Message]) -> ChatCompletion:
    """Send the whole conversation so far, plus the list of tools, to the model."""
    response = client.chat.completions.create(
        model=config.MODEL,
        messages=messages,
        tools=TOOLS,
        max_tokens=config.MAX_TOKENS,
        extra_body=_provider_routing(),
    )
    if not response.choices:  # OpenRouter reports provider errors in the body
        raise _provider_error(response)
    return response

def _add_token_count_to(result: AgentResult, response: ChatCompletion) -> None:
    """Add this call's tokens to the total: every step sends the whole conversation again."""
    if response.usage:
        result.input_tokens += response.usage.prompt_tokens
        result.output_tokens += response.usage.completion_tokens


def _run_tool(call: ChatCompletionMessageToolCallUnion) -> Step:
    """Run one tool the model asked for, and record it as a span in the trace."""
    if call.type != "function":  # we only offer function tools, see tools.py
        raise ValueError(f"The model asked for a '{call.type}' tool, which this agent does not have.")
    name = call.function.name
    try:
        arguments = json.loads(call.function.arguments or "{}")
    except json.JSONDecodeError:  # the model wrote invalid JSON
        arguments = {}
    with tracing.tool_span(name, arguments) as record:
        output = call_tool(name, arguments)
        record(output)
    return Step(name, arguments, output)


def _final_answer(choice: Choice) -> str:
    """The model's last message, with a note if it ran out of room to finish it.
    Private data never leaves: the output filter runs on every answer."""
    answer = choice.message.content or "(the model returned nothing)"
    if choice.finish_reason == "length":
        answer += f"\n\n(cut off at {config.MAX_TOKENS} tokens)"
    return _remove_private_data(answer)


def _client() -> OpenAI:
    if not config.API_KEY:
        raise SystemExit("No API key found. Copy .env.example to .env and fill in LLM_API_KEY.")
    return OpenAI(base_url=config.BASE_URL, api_key=config.API_KEY)


def _provider_routing() -> dict:
    """Extra request fields that pin the OpenRouter provider (see config.PROVIDER)."""
    if not config.PROVIDER or "openrouter.ai" not in config.BASE_URL:
        return {}
    return {"provider": {"order": [config.PROVIDER], "allow_fallbacks": False}}


def _provider_error(response: ChatCompletion) -> ProviderError:
    """Turn OpenRouter's error-in-the-body into a readable exception."""
    error = (response.model_extra or {}).get("error") or {}
    if not isinstance(error, dict):
        return ProviderError(str(error))
    raw = (error.get("metadata") or {}).get("raw")  # the provider's own message
    return ProviderError(f"{error.get('message', 'no answer')} {raw or ''}".strip())
