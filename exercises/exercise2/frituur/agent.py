"""The agent: a model that can call tools, in a loop.

Every agent, however fancy, comes down to this loop:

    1. send the conversation to the model
    2. did it ask for tools? run them, add their results to the conversation, go to 1
    3. no tools asked for? then its message is the answer

agno (https://docs.agno.com) runs that loop. build_agent() sets it up: the model,
the system prompt, the tools, and any skills and MCP servers. run_agent() asks it
one question and returns the answer and the tool calls that led to it.
"""

import asyncio
import time
from dataclasses import dataclass, field
from pathlib import Path

from agno.agent import Agent
from agno.exceptions import StopAgentRun
from agno.models.openai.like import OpenAILike
from agno.run.base import RunStatus
from agno.skills import LocalSkills, Skills

from frituur import config, tracing
from frituur.mcp_servers import mcp_servers
from frituur.tools import TOOLS

SYSTEM_PROMPT = """You are the assistant of Frituur 't Visserke, a Belgian frituur.
You help the owner, Rita, with questions about her business. Use the tools to answer."""

SKILLS_DIR = Path(__file__).parent / "skills"
TOO_MANY_STEPS = "(the agent stopped: too many steps)"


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


def build_agent(system_prompt: str = SYSTEM_PROMPT) -> Agent:
    skills = _skills()
    if skills:  # tell the model which skills exist; it loads one when it needs it
        system_prompt += "\n\n" + skills.get_system_prompt_snippet()
    return Agent(
        model=OpenAILike(
            id=config.MODEL,
            base_url=config.BASE_URL,
            api_key=config.API_KEY,
            max_tokens=config.MAX_TOKENS,  # per model call
            extra_body=_provider_routing(),
        ),
        system_message=system_prompt,  # sent as is: agno adds nothing to it
        tools=[*TOOLS, *mcp_servers()],
        skills=skills,
        tool_hooks=[_stop_after_max_steps],
        telemetry=False,  # agno sends usage data to agno by default
    )


def run_agent(
    question: str,
    system_prompt: str = SYSTEM_PROMPT,
    metadata: dict | None = None,
    session_id: str | None = None,
) -> AgentResult:
    """Answer one question.

    If Phoenix is running, the whole run is one trace; metadata (e.g. the run
    label and question id) is attached to it so you can filter on it."""
    if not config.API_KEY:
        raise SystemExit("No API key found. Copy .env.example to .env and fill in LLM_API_KEY.")
    agent = build_agent(system_prompt)
    started = time.perf_counter()
    with tracing.agent_span(question, metadata, session_id, system_prompt) as span:
        # arun, not run: only the async run connects to MCP servers
        run = asyncio.run(agent.arun(question, session_id=session_id))
        stopped = any(t.result == TOO_MANY_STEPS for t in run.tools or [])
        result = AgentResult(
            question=question,
            answer=TOO_MANY_STEPS if stopped else run.content or "(the model returned nothing)",
            steps=[Step(t.tool_name, t.tool_args or {}, str(t.result)) for t in run.tools or []],
            input_tokens=run.metrics.input_tokens if run.metrics else 0,
            output_tokens=run.metrics.output_tokens if run.metrics else 0,
            trace_id=span.trace_id,
            span_id=span.span_id,
        )
        if run.status == RunStatus.error:  # network errors, rate limits, prompt too long...
            result.error, result.answer = result.answer, ""
            span.set_error(result.error)
        span.set_output(result.answer)
    result.seconds = round(time.perf_counter() - started, 1)
    return result


def _stop_after_max_steps(function_name: str, function_call, arguments: dict, run_context):
    """A tool hook: agno calls it around every tool call. It stops the agent after
    config.MAX_STEPS model calls, a guard rail against runaway costs. (agno's own
    tool_call_limit doesn't: a model that keeps asking for tools runs forever.)"""
    model_calls = sum(m.role == "assistant" for m in run_context.messages or [])
    if model_calls >= config.MAX_STEPS:
        raise StopAgentRun(TOO_MANY_STEPS)
    return function_call(**arguments)


def _skills() -> Skills | None:
    """The skills in frituur/skills/, or None if there are none: agno adds its
    skill tools to every request as soon as you give it a Skills, even an empty one."""
    skills = Skills(loaders=[LocalSkills(str(SKILLS_DIR))])
    return skills if skills.get_all_skills() else None


def _provider_routing() -> dict | None:
    """Extra request fields that pin the OpenRouter provider (see config.PROVIDER)."""
    if not config.PROVIDER or "openrouter.ai" not in config.BASE_URL:
        return None
    return {"provider": {"order": [config.PROVIDER], "allow_fallbacks": False}}
