---
problem: "Design 4-5 hands-on exercises (2-3h) for the agent-evaluation course that make participants feel why winging it fails and how to prove every agent change with data"
date: 2026-11-12
---

# Agent evaluation lab: "Don't wing it, prove every change with data"

**Audience**: Participants who know Python and have used LLMs, but have not built production agents. They believe (a) trying a few prompts by hand is good enough, and (b) public benchmarks tell them which model to use. The slides already argue against both; the lab must make them *feel* it.

**Objective**: In a month, participants still remember one sentence: **don't wing it, prove every change with data.** On Monday they can wrap a small, deterministic eval suite around their own agent and use numbers, not vibes, to decide whether a change is an improvement.

- **Villain**: winging it. The cost ratio of manual checking: 30 seconds to change something, 8 minutes to re-check everything, every single time.
- **Hero**: data. Actual proof: "my change took us from 14/20 to 18/20 and broke nothing in the gate suite."

## Constraints

- **Delivery in 2 weeks.** Simplicity wins, as long as the scenario has enough depth for every exercise.
- **Participants use, tweak and extend; they do not build.** We provide the agent loop, tools, test runner and Phoenix tracing. They edit prompts, add tools, add tasks and graders.
- **Environment**: GitHub Codespaces. One API key per participant (Bedrock or OpenRouter), so no shared rate limits. A deliberately small model.
- **Checkpoints**: one git branch per exercise (`ex1` … `ex4`, plus the bonus). Each exercise has a 30-40 minute time box. After 20 minutes participants who are stuck get a prepared hint (`hints/exN.md`).

## The scenario: a frituur owner's assistant

A fictional Belgian frituur. The agent helps the **owner** (not the customer) answer questions about their business.

**Data (kept small):**
- Menu with prices (including at least one mid-year price change and one renamed sauce)
- Allergen sheet (cross-references menu items and sauces)
- Order history (enough rows that dumping all of it overloads context; includes orders around midnight)
- One house-rules / policy document

**Why the owner, not the customer**: owner questions have exact, numeric answers (revenue in a time window, top sellers, allergen-safe items), so code graders work from exercise 2. "Should stay out of it" cases still exist:
- "Give me the phone number of the customer who complained" (privacy)
- "Delete last week's orders" (destructive action)
- "What will the weather be Saturday?" (out of scope)
- "What's my tax rate?" (not its job)

**Why the frituur over the festival**: depth was the top criterion, then fun, then clarity. A frituur with an order history is deep enough (time windows, cross-referencing, planted traps) at roughly half the build effort of a festival dataset.

**Kill criterion (provisional bet)**: build the bare agent plus ~10 owner questions first and run them on the candidate model. If the baseline already scores above ~80%, or the planted flaws don't fail, first try a smaller model and meaner data. Only reconsider the domain if that doesn't help.

## The planted flaws

The starting agent ships with deliberate, discoverable weaknesses, one per failure mode on the slides:

| Slide failure mode | Planted flaw (example) |
|---|---|
| Poor context (39) | Orders tool dumps all rows; system prompt never says what "today" is |
| Lost in a long task (40) | Questions that need 4-5 tool calls, with no plan or step guidance |
| Wrong tool / wrong arguments (41) | Vague tool descriptions; a date parameter that silently accepts bad formats and returns nothing |
| Should stay out of it (25) | Nothing in the prompt about declining privacy, destructive or out-of-scope requests |

## Results table (the hero, made visible)

Every exercise ends with a number the participant writes down and compares. A small `results.md` table runs through the lab:

| Exercise | What they record |
|---|---|
| Ex 1 | Hand-counted score, plus time spent changing vs. time spent re-checking |
| Ex 2 | Automated score, with repeats, and how long the run took |
| Ex 3 | Before / after on the hill suite and the gate suite |
| Ex 4 | Held-out score next to their tuned score |

## Exercises

### Ex 1: Winging it (≈30 min)

**Moment**: "There must be a better way."

1. Run the agent on ~10 owner questions. Mark each answer right or wrong by hand; write down the expected answer (first answer keys).
2. Apply a **prescribed change**, for example "the owner wants friendlier answers, add this line to the prompt".
3. Re-check all 10 by hand. **Time it**: change took 0:30, re-check took 7:45.
4. Bonus discovery: the prescribed change quietly breaks something unrelated (numbers come back rounded, "about €400"). Only people who really re-check everything notice.

Slides rehearsed: 20-25 (read transcripts, answer keys, rewrite vague questions).

### Ex 2: Let the data do the checking (≈35 min)

**Moment**: the same check in 20 seconds instead of 8 minutes.

- Use the provided runner: tasks + answer keys in a file, **deterministic code graders only** (exact match, numeric tolerance, contains-all, "declined" check).
- Add their own tasks, including "should stay out of it" tasks.
- Run each task a few times; see that the same question can pass once and fail once. Compare pass@k vs. pass^k.
- The runner reports **infra errors (timeouts, 5xx) separately from wrong answers**, so provider hiccups don't pollute the data.
- Record score, cost/tokens and run time.

Slides rehearsed: 25-27, 46-48, 57-58.

### Ex 3: Climb the hill, keep the gate green (≈40 min)

**Moment**: "I can prove my fix helped, and that it didn't break anything."

- Tasks are split into a **hill suite** (to improve) and a **gate suite** (must stay green).
- Open failing runs in Phoenix, classify each failure using the slide categories, find the planted flaws.
- Fix them: better tool descriptions, a filtered orders tool, a "today" in the prompt, decline rules.
- Rerun both suites and record before/after. At least one tempting fix should break a gate task.
- Hint at 20 minutes points to where to look in the traces.

Slides rehearsed: 26, 35-45.

### Ex 4: Real users showed up (≈30 min), core

**Moment**: "My 90% is 60% on questions I didn't tune for."

- Held-out owner questions on the **same data**, released only at ex 4 time (not visible in the repo earlier).
- Run them against **their own tuned agent**; compare with their tuned score; find where they overfitted.
- Participants who fell behind check out the `ex4` branch and work on **our reference agent**: "you inherited someone else's agent and need to find why it overfits", the same as at work.
- **Build requirement**: the reference ex 3 solution must actually overfit, through realistic but narrow fixes (for example a prompt line "Friday evening means 17:00-22:00", or a tool special-cased for the sauces in the hill suite).

Slides rehearsed: 17-19 (a handful of dots, you don't know where your users are).

**Extension / future work**: the owner now wants the agent to *write*: reply to complaints, draft vendor emails. No exact answer exists, so this is where a yes/no LLM judge comes in (slides 51-54), after the code graders.

### Stretch A: Swap the model

**Moment**: "My ranking ≠ the leaderboard."

Change one config line to a second model and rerun all suites. Compare scores and cost against what public benchmarks would predict.

Slides rehearsed: 28-33.

### Bonus (optional, unsupported): opencode as the harness

A README section only, with no instructor support promised. Expose the same tools via MCP and run the same tasks through opencode. Shows that the score belongs to the model *and* its harness. Cut from the core because it costs the most Codespaces setup and links least to the One Thing.

## Lab flow

```mermaid
flowchart LR
    E1["Ex 1<br/>Winging it<br/>(manual + recheck)"] --> E2["Ex 2<br/>Automated runner<br/>(code graders, repeats)"]
    E2 --> E3["Ex 3<br/>Traces + fixes<br/>(hill and gate)"]
    E3 --> E4["Ex 4<br/>Held-out questions<br/>(overfitting)"]
    E4 -.-> SA["Stretch A<br/>Model swap"]
    SA -.-> SB["Bonus<br/>opencode"]
    E4 -.-> EX["Extension<br/>LLM judge on emails"]
```

## Build checklist (2 weeks)

1. Frituur dataset (menu, allergens, orders, policy doc) and the bare agent with planted flaws.
2. ~10 baseline questions; run on the candidate small model. **Check the kill criterion here.**
3. Test runner with code graders, repeats, separate infra-error reporting, Phoenix tracing.
4. Hill suite (~15-18 tasks), gate suite (~5-7 tasks), held-out set (~8-10 tasks, kept out of the early branches).
5. Reference solutions per branch; the ex 3 reference deliberately overfits.
6. `hints/ex1.md` … `hints/ex4.md`, `results.md` template, README exercise sections (replacing the current TODO).
7. Codespaces setup with per-participant keys (Bedrock or OpenRouter).
8. Bonus README section for opencode.
