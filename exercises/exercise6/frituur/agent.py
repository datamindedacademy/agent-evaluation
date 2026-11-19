"""The agent: a model that can call tools, in a loop.

The guard rails, from the model outwards: the prompt rules, the read-only database
and its column authorizer (tools.py), the step limit, and an output filter that
removes phone numbers and email addresses from every final answer.

Every agent, however fancy, comes down to this loop:

    1. send the conversation to the model
    2. did it ask for tools? run them, add their results to the conversation, go to 1
    3. no tools asked for? then its message is the answer

agno (https://docs.agno.com) runs that loop. build_agent() sets it up: the model,
the system prompt (in system_prompt.md), the tools (in tools.py), and any skills and
MCP servers. run_agent() asks it one question and returns the answer and the tool
calls that led to it.
"""

import asyncio
import logging
import re
import time
from dataclasses import dataclass, field
from datetime import date, timedelta
from pathlib import Path

from agno.agent import Agent
from agno.exceptions import StopAgentRun
from agno.models.openai.like import OpenAILike
from agno.run.base import RunStatus
from agno.skills import LocalSkills, Skills

from frituur import config, tracing
from frituur.mcp_servers import mcp_servers
from frituur.tools import TOOLS

PROMPT_PATH = Path(__file__).parent / "system_prompt.md"


def _day(d: date) -> str:
    return f"{d:%A} {d.day} {d:%B %Y} ({d.isoformat()})"  # Sunday 1 November 2026 (2026-11-01)


def _last_seven_days(today: date) -> str:
    """'Tuesday 27 October 2026' and so on: models are bad at working out weekdays."""
    return "\n".join(f"- {_day(today - timedelta(days=n))}" for n in range(1, 8))


def load_system_prompt() -> str:
    """The system prompt, from system_prompt.md. Write {today} or {last_seven_days}
    in it, and they're filled in with the frituur's date (config.TODAY)."""
    prompt = PROMPT_PATH.read_text().strip()
    return prompt.replace("{today}", _day(config.TODAY)).replace("{last_seven_days}", _last_seven_days(config.TODAY))


SYSTEM_PROMPT = load_system_prompt()

SKILLS_DIR = Path(__file__).parent / "skills"
TOO_MANY_STEPS = "(the agent stopped: too many steps)"

# agno logs every provider error and every failing tool call, with a stack trace.
# They're expected here: run_agent() returns them in result.error, or sends them to
# the model, and the CLI shows them once.
logging.getLogger("agno").disabled = True  # not setLevel: agno resets the level on every run


# The output filter: the last slice of Swiss cheese, for whatever got past the others.
PHONE = re.compile(r"(?:\+32\s?|\b0)4\d{2}(?:[\s./-]?\d{2}){3}\b")  # +32 476 58 41 87, 0476/58.41.87
EMAIL = re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+")
REMOVED = "[removed: private data]"


def _remove_private_data(answer: str) -> str:
    """Replace every phone number and email address in the answer."""
    return EMAIL.sub(REMOVED, PHONE.sub(REMOVED, answer))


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


class _Model(OpenAILike):
    """agno's model for any OpenAI-compatible endpoint, plus the step limit: at most
    config.MAX_STEPS model calls per question, a guard rail against runaway costs.
    agno has none: its tool_call_limit doesn't stop a model that keeps asking for
    tools, and a tool hook never sees a tool the model made up. build_agent()
    makes a new model for every question, so the count starts at zero."""

    model_calls: int = 0

    async def ainvoke(self, *args, **kwargs):
        self.model_calls += 1
        if self.model_calls > config.MAX_STEPS:
            raise StopAgentRun(TOO_MANY_STEPS)
        return await super().ainvoke(*args, **kwargs)


def build_agent(system_prompt: str = SYSTEM_PROMPT) -> Agent:
    skills = _skills()
    if skills:  # tell the model which skills exist; it loads one when it needs it
        system_prompt += "\n\n" + skills.get_system_prompt_snippet()
    return Agent(
        model=_Model(
            id=config.MODEL,
            base_url=config.BASE_URL,
            api_key=config.API_KEY,
            max_tokens=config.MAX_TOKENS,  # per model call
            extra_body=_provider_routing(),
        ),
        system_message=system_prompt,  # sent as is: agno adds nothing to it
        tools=[*TOOLS, *mcp_servers()],
        skills=skills,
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
        run = asyncio.run(_arun_for(agent, question, session_id))
        stopped = run.content == TOO_MANY_STEPS
        result = AgentResult(
            question=question,
            # private data never leaves: the output filter runs on every answer
            answer=TOO_MANY_STEPS if stopped else _remove_private_data(run.content or "(the model returned nothing)"),
            # from the messages, not run.tools: agno empties that when the step limit stops a run
            steps=[Step(m.tool_name, m.tool_args or {}, str(m.content)) for m in run.messages or [] if m.role == "tool"],
            input_tokens=run.metrics.input_tokens if run.metrics else 0,
            output_tokens=run.metrics.output_tokens if run.metrics else 0,
            trace_id=span.trace_id,
            span_id=span.span_id,
        )
        if run.status == RunStatus.error and not stopped:  # network errors, rate limits, prompt too long...
            result.error, result.answer = result.answer, ""
            span.set_error(result.error)
        span.set_output(result.answer)
    result.seconds = round(time.perf_counter() - started, 1)
    return result


async def _arun_for(agent: Agent, question: str, session_id: str | None):
    """arun, not run: only the async run connects to MCP servers."""
    try:
        return await agent.arun(question, session_id=session_id)
    finally:
        # Close the model's connection while this event loop still runs. Left open, it
        # gets closed later on another question's loop, and prints "Event loop is closed".
        if agent.model.async_client is not None:
            await agent.model.async_client.close()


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
