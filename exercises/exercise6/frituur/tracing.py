"""Send traces to Phoenix, if it is running.

Start Phoenix in a second terminal with `uv run phoenix serve`, then open
http://localhost:6006. Each question becomes one trace: an agent span with the
model calls (traced automatically from the OpenAI SDK) and the tool calls
inside it. Each `frituur run` is one Phoenix session, so you can open all 15
traces of a run together.

If Phoenix is not running, tracing is off and nothing else changes.
"""

import json
import socket
from collections.abc import Callable, Iterator
from contextlib import contextmanager
from urllib.parse import urlparse

from opentelemetry import trace

from frituur import config

_tracer = None
_provider = None


def _phoenix_is_up() -> bool:
    url = urlparse(config.PHOENIX_URL)
    try:
        with socket.create_connection((url.hostname, url.port or 80), timeout=0.5):
            return True
    except OSError:
        return False


def setup() -> bool:
    """Turn tracing on if Phoenix is reachable. Returns whether it is on."""
    global _tracer, _provider
    if _tracer is not None:
        return True
    if not config.TRACING or not _phoenix_is_up():
        return False
    from openinference.instrumentation.openai import OpenAIInstrumentor
    from phoenix.otel import register

    _provider = register(
        project_name=config.PHOENIX_PROJECT,
        endpoint=f"{config.PHOENIX_URL}/v1/traces",
        batch=True,
        verbose=False,
    )
    OpenAIInstrumentor().instrument(tracer_provider=_provider)
    _tracer = _provider.get_tracer("frituur")
    return True


def enabled() -> bool:
    return _provider is not None


def flush() -> None:
    if _provider is not None:
        _provider.force_flush()


def trace_url(trace_id: str | None) -> str | None:
    return f"{config.PHOENIX_URL}/redirects/traces/{trace_id}" if trace_id else None


def session_url(session_id: str) -> str:
    return f"{config.PHOENIX_URL}/redirects/sessions/{session_id}"


class _NoSpan:
    trace_id = None
    span_id = None

    def set_output(self, value: str) -> None:
        pass

    def set_error(self, message: str) -> None:
        pass


class _AgentSpan:
    def __init__(self, span: trace.Span) -> None:
        self._span = span
        self.trace_id = format(span.get_span_context().trace_id, "032x")
        self.span_id = format(span.get_span_context().span_id, "016x")

    def set_output(self, value: str) -> None:
        self._span.set_attribute("output.value", value)

    def set_error(self, message: str) -> None:
        self._span.set_status(trace.Status(trace.StatusCode.ERROR, message))


@contextmanager
def agent_span(
    question: str,
    metadata: dict | None = None,
    session_id: str | None = None,
    system_prompt: str = "",
) -> Iterator[_AgentSpan | _NoSpan]:
    """One trace per question. metadata (e.g. run label, question id) is put
    on every span inside it, so you can filter on it in Phoenix. The system
    prompt goes in the metadata of this top span only, so you see it as soon
    as you open a trace."""
    if _tracer is None:
        yield _NoSpan()
        return
    from openinference.instrumentation import using_attributes

    metadata = {"model": config.MODEL, "provider": config.PROVIDER, **(metadata or {})}
    with using_attributes(session_id=session_id or "", metadata=metadata):
        with _tracer.start_as_current_span(
            "frituur_agent",
            attributes={
                "openinference.span.kind": "AGENT",
                "input.value": question,
                "metadata": json.dumps({**metadata, "system_prompt": system_prompt}),
                **({"session.id": session_id} if session_id else {}),
            },
        ) as span:
            yield _AgentSpan(span)


@contextmanager
def tool_span(name: str, arguments: dict) -> Iterator[Callable[[str], None]]:
    """One span per tool call, with its arguments and result."""
    if _tracer is None:
        yield lambda result: None
        return
    with _tracer.start_as_current_span(
        name,
        attributes={
            "openinference.span.kind": "TOOL",
            "tool.name": name,
            "input.value": json.dumps(arguments),
            "input.mime_type": "application/json",
        },
    ) as span:
        yield lambda result: span.set_attribute("output.value", result)

