# Agent evaluation

[![Dataminded Academy](https://raw.githubusercontent.com/datamindedacademy/branding/main/assets/badge.svg)](https://github.com/datamindedacademy)
[![Open in GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/datamindedacademy/agent-evaluation)

Agents in production need fixes and improvements to stand the test of time, and the only way to make them with enough guarantees is to monitor the agent and build robust benchmarks that measure its performance. This course shows how to design that benchmark, judge its results and follow an agent through its traces. Agentic AI Foundations uses a proxy to see what a harness sends to the model; this course uses traces to evaluate and debug the agent. In the hands-on parts you build a benchmark for an agent and use its traces to find out why it fails.

## Getting started in GitHub Codespaces

Click the badge above, or **Code → Codespaces → Create codespace on main** on the repository page. The devcontainer builds Python 3.14 and `uv`, then runs `uv sync`. The first build takes a few minutes.

## Getting started locally

You need [uv](https://docs.astral.sh/uv/getting-started/installation/). Then:

```bash
uv sync
```

Run anything through `uv run`.

## The exercises

You work on an agent for **Frituur 't Visserke**. Its owner, Rita, asks it questions about her business: prices, allergens, orders, reviews. The agent can read the frituur's database (menu, orders from January to October 2026, reviews, suppliers) and three documents: the house rules, the menu changes and Rita's logbook. In the frituur world, **today is Sunday 1 November 2026**.

Put your API key in `exercises/.env`; every exercise reads it from there:

```bash
cd exercises
cp .env.example .env    # then fill in LLM_API_KEY
```

Start Phoenix in a second terminal and leave it running. Every question the agent answers becomes a trace there:

```bash
cd exercises/exercise1
uv run phoenix serve    # then open http://localhost:6006
```

| Exercise | What you do |
|---|---|
| [1. Winging it](exercises/exercise1/README.md) | Judge the agent's answers by hand, change one line, judge them all again |
| [2. Let the data do the checking](exercises/exercise2/README.md) | Grade with code, check the graders against your own verdicts, repeat every question |

Each exercise folder is a complete project: run its commands from inside that folder with `uv run frituur ...`. The database and documents are shared, in `exercises/world/`.

## Working on the slides

Slides use [Slidev](https://sli.dev) with the local Dataminded theme in `theme/`. The `.claude/skills/academy-slides/` skill holds the outline-to-slides workflow for Claude Code.

```bash
npm install
npm run dev     # hot reload, press "p" for presenter mode
npm run pdf     # export agent-evaluation.pdf
npm run pptx    # export to PowerPoint
```

The outline is the source of truth: change `outline.md` first, then ask Claude Code to update the slides from the outline. Never edit `slides.md` on its own.

## License

[MIT](LICENSE).
