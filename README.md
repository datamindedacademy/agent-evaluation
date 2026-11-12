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

Everything for the exercises lives in `exercises/`. Work from there, and put your API key in a `.env` file:

```bash
cd exercises
cp .env.example .env    # then fill in LLM_API_KEY
```

Start Phoenix in a second terminal and leave it running. Every question the agent answers becomes a trace there, which you'll need from exercise 3 on:

```bash
cd exercises
uv run phoenix serve    # then open http://localhost:6006
```

What's where, inside `exercises/`:

| Path | What it is |
|---|---|
| `frituur/agent.py` | The agent loop and its system prompt |
| `frituur/tools.py` | The tools the agent can call |
| `frituur/tracing.py` | Sends every run to Phoenix as a trace |
| `frituur/world/` | The database and the documents |
| `questions/ex1.yaml` | 15 questions with their answer keys |
| `results.md` | Where you write down your scores |

### Exercise 1: winging it

1. Ask the agent something and watch which tools it calls:

   ```bash
   uv run frituur ask "How much does a large portion of fries cost?"
   ```

2. Ask all 15 questions, then judge every answer yourself against the answer key. Press `t` to see the tool calls behind an answer.

   ```bash
   uv run frituur run --label baseline
   uv run frituur judge
   ```

   Write the score and how long the judging took in `results.md`.

3. Rita wants friendlier answers. Add this line to `SYSTEM_PROMPT` in `frituur/agent.py`:

   > Always answer in a warm, chatty tone, like you're talking to a regular at the counter, and round numbers so they're easy to read.

   Write down how long that change took you.

4. Did it break anything? There's only one way to know: run and judge all 15 again.

   ```bash
   uv run frituur run --label friendlier
   uv run frituur judge
   uv run frituur runs     # compare your runs
   ```

   How long did the change take, and how long did checking it take? Now picture doing this for every prompt tweak, every new tool and every new model.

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
