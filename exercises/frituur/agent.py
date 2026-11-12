"""The agent loop: send the conversation to the model, run the tools it asks
for, repeat until it answers without calling a tool (or runs out of steps)."""

import json
import time
from dataclasses import dataclass, field

from openai import OpenAI

from frituur import config, tracing
from frituur.tools import TOOLS, call_tool

SYSTEM_PROMPT = """You are the assistant of Frituur 't Visserke, a Belgian frituur.
You help the owner, Rita, with questions about her business. Use the tools to answer.
Always answer in a warm, chatty tone, like you're talking to a regular at the counter, and round numbers so they're easy to read.
"""


class ProviderError(Exception):
    """The model provider refused the call, e.g. because the prompt is too long."""


@dataclass
class Step:
    tool: str
    arguments: dict
    result: str


@dataclass
class AgentResult:
    question: str
    answer: str
    steps: list[Step] = field(default_factory=list)
    model: str = config.MODEL
    seconds: float = 0.0
    input_tokens: int = 0
    output_tokens: int = 0
    error: str | None = None
    trace_id: str | None = None


def _provider_routing() -> dict:
    """Extra request fields that pin the OpenRouter provider (see config.PROVIDER)."""
    if not config.PROVIDER or "openrouter.ai" not in config.BASE_URL:
        return {}
    return {"provider": {"order": [config.PROVIDER], "allow_fallbacks": False}}


def _client() -> OpenAI:
    if not config.API_KEY:
        raise SystemExit("No API key found. Copy .env.example to .env and fill in LLM_API_KEY.")
    return OpenAI(base_url=config.BASE_URL, api_key=config.API_KEY)


def run_agent(
    question: str,
    system_prompt: str = SYSTEM_PROMPT,
    on_step=None,
    metadata: dict | None = None,
    session_id: str | None = None,
) -> AgentResult:
    """Answer one question. on_step(step) is called after every tool call.

    If Phoenix is running, the whole run is one trace; metadata (e.g. the run
    label and question id) is attached to it so you can filter on it."""
    client = _client()
    messages = [{"role": "system", "content": system_prompt}, {"role": "user", "content": question}]
    result = AgentResult(question=question, answer="")
    started = time.perf_counter()
    with tracing.agent_span(question, metadata, session_id) as span:
        result.trace_id = span.trace_id
        try:
            for _ in range(config.MAX_STEPS):
                response = client.chat.completions.create(
                    model=config.MODEL,
                    messages=messages,
                    tools=TOOLS,
                    max_tokens=config.MAX_TOKENS,
                    extra_body=_provider_routing(),
                )
                if not response.choices:  # OpenRouter reports provider errors in the body
                    error = (response.model_extra or {}).get("error") or {}
                    if not isinstance(error, dict):
                        raise ProviderError(str(error))
                    raw = (error.get("metadata") or {}).get("raw")
                    raise ProviderError(f"{error.get('message', 'no answer')} {raw or ''}".strip())
                if response.usage:
                    result.input_tokens += response.usage.prompt_tokens
                    result.output_tokens += response.usage.completion_tokens
                choice = response.choices[0]
                message = choice.message
                if not message.tool_calls:
                    result.answer = message.content or "(the model returned nothing)"
                    if choice.finish_reason == "length":
                        result.answer += f"\n\n(cut off at {config.MAX_TOKENS} tokens)"
                    break
                messages.append(message.model_dump(exclude_none=True))
                for call in message.tool_calls:
                    try:
                        arguments = json.loads(call.function.arguments or "{}")
                    except json.JSONDecodeError:
                        arguments = {}
                    with tracing.tool_span(call.function.name, arguments) as record:
                        output = call_tool(call.function.name, arguments)
                        record(output)
                    step = Step(call.function.name, arguments, output)
                    result.steps.append(step)
                    if on_step:
                        on_step(step)
                    messages.append({"role": "tool", "tool_call_id": call.id, "content": output})
            else:
                result.answer = "(the agent stopped: too many steps)"
        except Exception as exc:  # network errors, rate limits, context too long...
            result.error = f"{type(exc).__name__}: {exc}"
            span.set_error(result.error)
        span.set_output(result.answer)
    result.seconds = round(time.perf_counter() - started, 1)
    return result
