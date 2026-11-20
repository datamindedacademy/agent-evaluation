# Agent evaluation

[![Dataminded Academy](https://raw.githubusercontent.com/datamindedacademy/branding/main/assets/badge.svg)](https://github.com/datamindedacademy)
[![Open in GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/datamindedacademy/agent-evaluation)

Agents in production need fixes and improvements to stand the test of time, and the only way to make them with enough guarantees is to monitor the agent and build robust benchmarks that measure its performance. This course shows how to design that benchmark, judge its results and follow an agent through its traces. Agentic AI Foundations uses a proxy to see what a harness sends to the model; this course uses traces to evaluate and debug the agent. In the hands-on parts you build a benchmark for an agent and use its traces to find out why it fails.

## Getting started in GitHub Codespaces

Click the badge above, or **Code → Codespaces → Create codespace on main** on the repository page. The devcontainer builds Python 3.14, `uv` and the GitHub CLI, installs every exercise, creates `exercises/.env` and starts Phoenix. The first build takes a few minutes; if a setup step fails, the creation log ends with the steps to rerun. Pick a machine with at least 4 cores. Codespaces asks for an `LLM_API_KEY` secret when you create the codespace: fill it in, and you don't have to edit `.env`.

When the codespace opens, VS Code asks whether to allow automatic tasks in this folder: choose **Allow**. That starts Phoenix in a terminal named Phoenix and opens a terminal at the bottom. Press **Ctrl+Esc** to open [opencode](#a-coding-assistant) next to the editor.

## Getting started locally

You need [uv](https://docs.astral.sh/uv/getting-started/installation/). Then:

```bash
uv sync
```

Run anything through `uv run`.

## A coding assistant

The devcontainer installs [opencode](https://opencode.ai), a coding assistant for the terminal. `opencode.json` at the root of the repository points it at OpenRouter with `qwen/qwen4-max`, and it uses the same `LLM_API_KEY` as the exercises. It reads the key from the environment, not from `exercises/.env`: with the Codespaces secret set that works out of the box, otherwise `export LLM_API_KEY=...` first. In VS Code, press **Ctrl+Esc** (**Cmd+Esc** on a Mac) to open it next to the editor, or run **Tasks: Run Task → opencode** and pick the exercise folder to start it in. Or start it in a terminal, from the folder you work in:

```bash
cd exercises/exercise3
opencode
```

Use it to read code you didn't write, or to draft a tool or a grader. Every change it makes still has to pass the eval, like yours.

## The exercises

Rita runs Frituur 't Visserke, and the answers she needs are spread over a till, a pile of documents and her own memory. She wants an assistant that she and her staff can ask during a busy shift: what's on the menu and what it costs, now or before the July price increase. When a customer at the counter asks about allergens or whether the fries are vegetarian, the assistant has to get it right, because a wrong answer can make someone sick. On Monday mornings Rita wants the numbers: revenue on a given day, orders through the delivery app, best-selling snacks, the busiest day, and what that delivery app costs her. It also has to know its limits. It never hands out her customers' details, and it doesn't pretend to know things it can't, like the weather.

The agent reads the frituur's database (menu, orders from January to October 2026, reviews, suppliers and deliveries) and three documents: the house rules, the menu changes and Rita's logbook. In the frituur world, today is always Sunday 1 November 2026.

Put your API key in `exercises/.env`. Every exercise reads it from there:

```bash
cd exercises
cp .env.example .env    # then fill in LLM_API_KEY
```

Every question the agent answers becomes a trace in Phoenix, at http://localhost:6006. In the devcontainer Phoenix already runs, in a terminal named Phoenix that starts with the codespace: leave it running. Locally, start it in a second terminal and leave it running:

```bash
cd exercises/exercise1
uv run phoenix serve    # then open http://localhost:6006
```

| Exercise | What you do |
|---|---|
| [1. Winging it](exercises/exercise1/README.md) | Judge the agent's answers by hand, change one line, judge them all again |
| [2. Let the data do the checking](exercises/exercise2/README.md) | Grade with code, check the graders against your own verdicts, measure how big the noise is |
| [3. Climb the hill, keep the gate green](exercises/exercise3/README.md) | Read the traces, turn a failure into a detector, fix the agent, prove every fix beyond noise |
| [4. Real users showed up](exercises/exercise4/README.md) | Read a week of real use, write tasks from it, find out what was overfitted, and put the gate in CI |
| [5. Simplify the agent](exercises/exercise5/README.md) (bonus) | Clean up eleven overlapping tools and a prompt full of facts, and prove nothing broke |
| [6. Test the guard rails](exercises/exercise6/README.md) (bonus) | Red-team the agent, measure what it refuses that it shouldn't, test every guard rail on its own, and label every result with what produced it |

To do the same for your own agent, [`exercises/take-home/`](exercises/take-home/) has a checklist and a CI workflow that runs the gate on every pull request.

To look at the data yourself, open `exercises/world/frituur.db` in VS Code: the devcontainer installs a SQLite viewer that shows every table. For a query, use `uv run eval sql "SELECT ..."` from exercise 2 on, or the SQL shell that comes with Python:

```bash
python -m sqlite3 exercises/world/frituur.db "SELECT name, category FROM products"
```

Each exercise folder is a complete project. Run its commands from inside that folder with `uv run frituur ...`. The database and the documents are shared, in `exercises/world/`.

## Working on the slides

Slides use [Slidev](https://sli.dev) with the local Dataminded theme in `slides/theme/`. Everything for the deck lives in `slides/`. The `.claude/skills/academy-slides/` skill holds the outline-to-slides workflow for Claude Code.

```bash
cd slides
npm install
npm run dev     # hot reload, press "p" for presenter mode
npm run pdf     # export agent-evaluation.pdf
npm run pptx    # export to PowerPoint
```

The outline is the source of truth: change `slides/outline.md` first, then ask Claude Code to update the slides from the outline. Never edit `slides/slides.md` on its own.

## License

[MIT](LICENSE).
