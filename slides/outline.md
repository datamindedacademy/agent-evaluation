# Agent evaluation

**Module.** Agent evaluation, about 90 minutes of theory for data engineers (intermediate; they have done the earlier agentic AI modules and have been on call), then the hands-on lab (slides 43a–43n: the frituur and its assistant, then per exercise one question for the room, a slide with the answer and the task, and a hint slide). The concept plan this outline follows is `context/rework-plan-nov18-dry-run.md` (approved Nov 18), revised after the user's review of the first written deck (round 1, Nov 18); the research behind the blocks is in `source-material/research/A.md`–`F.md`. The dry-run deck is in git at `d5ba8bf`; its pages are the parts bin in `.rework/parts-bin/` (named by their old numbers), reuse markup that fits. The first written deck of this rework is in the working tree as it was before round 1; `.rework/outline-before-round1.md` is its outline.

**Promise.** After this module a participant can set up a first evaluation of their own agent: record its runs as traces, write references for ten real tasks, pick a grader per checkpoint, read a score as pass@k or pass^k, freeze what can move, and turn every failure a user finds into a test.

**Point of view.** We believe an agent is measured like an experiment: without measuring you can't answer any question about a change; one run is one sample; read the steps, not only the answer; check the outcome first with the cheapest grader that works; start small from real failures; and you are not your user. We advise against trusting a public leaderboard for your own agent, judging an agent on a demo run, a model judge for what code can check, and waiting for a perfect benchmark before shipping.

**Time slot.** About 90 minutes, 42 slides plus one backup, then 12 lab slides that stay up during the exercises, about two minutes per slide. No break slide: the speaker places the break live.

**Deck choices.**

| Choice | This deck |
|---|---|
| Threads | The loop: drawn big on 4 (the questions) and 42 (the answers). The on-call agent is the running example; its bug report on 3 is the wrong run we trace on 8–9 and fix on 30–33. |
| Recaps | One recap at the end of each of B, C, D and E: what you can now do (three lines) and one trade-off. The zoom-out (38–42) is the recap of the whole talk. No goal slides. |
| Example | The on-call agent is made up and we say so once, on 2; its slides carry no pill and no "illustrative" label. |
| Step shape | Beats per step, in the `Beat` field: problem (one moment on the on-call agent), principle (abstract, the term in bold and defined), how (on the on-call agent), learning (only when a real one exists). Recaps use `recap`; the zoom-out uses `zoom-out`; cover, divider, lab and end use `structure`; the backup uses `backup`. |
| Titles | Plain words that state the point. |
| Callbacks | The loop (4, 42); the bug report from 3 (8, 9, 30, 31, 33). |

**Threads.**
1. **The loop**: `EvalLoop`, drawn on 4 as four questions (Does it work? Why? Fix it. Better or worse?) with the on-ramp "Something broke / We want more", closed on 42 with the answers on its stations.
2. **The on-call agent for a data platform**: it searches runbooks and the data catalog, runs SQL or Python against the warehouse, and calls the orchestrator API (job status, rerun a job, open a ticket). Anchor task: "Why is the sales dashboard empty this morning?" The good run: it searches and finds the "late load" runbook page; queries yesterday's partition (0 rows); asks the orchestrator (the ingest job failed) and reruns it; answers "The load failed at 02:10, I reran it, data is back." The wrong run (3, 8, 9, 30, 31): the search returns the "dashboard refresh fails" page; the agent checks and reruns the dashboard refresh job; answers "The dashboard refresh had failed, I reran it." The dashboard stays empty. A lab specimen, never a plot: one moment per step.

**Hero slides.** 4 (the loop as the question), 9 (the span tree, one early slip), 17 (the grader as two choices), 22 (average, pass@k, pass^k), 25 (the benchmark schematic), 32 (hill and gate), 40 (Swiss cheese), 42 (the loop answered).

**Sections and budget.**

| Key | Section (`tag:`) | Steps | Slides | Minutes |
|---|---|---|---|---|
| A | The question | 0–1 | 1–4 | about 10 |
| B | One run | 2–4 | 6–15 | about 20 |
| C | Grading | 5–7 | 16–24 | about 18 |
| D | Many tasks | 8–9 | 25–29 | about 10 |
| E | Improve it | 10–12 | 30–37 | about 16 |
| F | Zoom-out | Z1–Z4, lab, end, backup | 38–45 | about 12 |
| G | Lab | exercises 1–4 | 43a–43l | about 115 (lab time) |

**Decided.**
1. Build-up: each concept arrives when its absence hurts. The loop is drawn on 4 and 42 only (the corner loop on 6–37 was removed after review, Nov 20).
2. One example agent, the on-call agent for a data platform, with the anchor task above. The deck opens on it (2), then on a bug a user reports (3): change in this deck means a bug fix or a new feature, both named on 3.
3. No knowledge agent (removed Nov 18): slides 5 and 36 are gone, along with the IN PRACTICE chips on 28 and 33. Slide numbers keep the gaps.
4. Beats per step; the abstract principle is never skipped; principles and terms are always there.
5. Step principles live in their step only. Big-picture principles (the five reasons, Swiss cheese, tasks over time) are named first in the zoom-out. The measuring principle ("without measuring you can't answer any of these") is said on 4.
6. The grader is two choices (what you look at × who looks); graders per capability come from one trace with several checkpoints, not a catalogue by agent type.
7. The first test set is the incident history: past tickets are tasks with known fixes (26).
8. No steps merged; traces come as early as possible (8–10).
9. Phoenix at 10, introduced as a tool (open source, a few lines to set up, every run recorded as a trace) with callouts on its screenshot; once more at 30. No tour.
10. Errors compound is said on 9, from the trace; no arithmetic on any slide (round 1 drops the 10 × 95%). 30 uses it only as the reason to note the first mistake.
11. Fix gets a simple example: a better description for the runbook search tool. On 3 the team first patches the prompt by feel; 31 shows the trace pointed elsewhere.
12. The task map lives in 41 only. Slide 26 says "start with ten past incidents".
13. Production's slice is the whole population of users, not "everything moves" (that stays with the benchmark on a frozen setup).
14. The trade-off from 3 closes on 40; 42 ends on the loop alone. Each recap names one trade-off of its section.
15. Disagreement between experts beyond the must-haves is not a defect but different user profiles; said once on 12, no reconciliation techniques; personalisation per profile is out of scope.
16. Beta testers' value is depth per person.
17. Learning moments are real learnings only, one line each, phrased as the lesson; a number or name appears only if it carries the point.
18. Each concept is said once, in its step, its recap or the zoom-out; any other repeat is a defect. A recap restates in a line, it never teaches again.
19. Terms: **reference** is the one word for what counts as right for an input (never "answer key", "golden" or "ground truth"; 12 says once that tools also call it an expected output, a golden or a reference solution). A **task** is an input plus its reference; a **trial** is one run of a task; a **test set** is a set of tasks; running the agent on a test set and grading each run is a **benchmark**. **Hill** = capability tasks, **gate** = regression tasks. **Outcome** is the one word for what the agent leaves behind (never "final state"). "Pin" for versions (model, API), "snapshot" for data. **Input, environment, outcome** are introduced on 2, on the on-call agent.
20. Each step's problem line says its reason in the exact words 39 uses, without calling it a reason: "Only an expert can tell" (11), "You don't know the tasks" (34), "Same input, different output" (6), "Everything moves" (27), "Errors compound" (9).
21. Public benchmarks get one spoken line on 25: they test a model in their own harness, not your agent with your tools on your tasks. No leaderboard slide; the coding benchmark of small local models is cut (round 1).
22. Judge bias is a backup slide (45).
23. Steps are not numbered on the slides or in the notes; the audience follows the questions, not a step count.
24. No "illustrative" label on any slide (round 1). The notes say once, on 2, that the on-call agent is made up; its numbers are not flagged again.
25. Cut in round 1: "An agent is more than a model" (folded into 2), "A leaderboard gives you a shortlist", "Where the 2023 paper got lost".

**Names.** No client or organisation name anywhere, on slides or in notes: Never "Atlas". Allowed names on slides: Phoenix (open source), Python, SQL. Evidence cards (`DmEvidence`) show names as published. Notes may name the public sources they cite (Anthropic, LlamaIndex, Ragas, Hamel Husain, Google); Linked content carries their URLs.

**Numbers.** Every team number gets `[verify]`. Numbers on the on-call agent are made up, which the notes say once on 2; no slide marks them.

**Colours.** Violet: look here now. Navy: the system. Grey: context or done. Coral: danger only (a failure, a hole).

**Shared pieces** (documented in `patterns.md`; never copy their SVG into a page).
- `EvalLoop` (4, 42), owned by F: the hub reads "Your agent"; 4 uses `:step="$clicks"` with the on-ramp "Something broke / We want more" shown from state 01; 42 fills the stations with this deck's answers.
- `DmCheese` (40), `DmTaskMap` (41), owned by F: the task map's clusters are the on-call agent's.
- `DmEvidence` (19, 34): as is.
- Not used: `DmHard`, `DmSystem`, `DmAgents`, `DmAnchor`, the goal pattern.

**Markers.** `[added]` (proposed, the speaker must accept), `[verify]` (unconfirmed), `[speaker: …]` (a fact only the speaker knows).

## 1. Agent evaluation

- **Section**: The question
- **Beat**: structure
- **Type**: Cover
- **Title**: Agent evaluation
- **Narrative**: Welcome. For the next hour and a half, one question: you fixed a bug in your agent, or added a feature. How do you know it worked? By the end you can set up a first evaluation of your own agent, and in the lab you build one.
- **Visual**: Cover layout. Subtitle "You changed your agent. Did it work?". `date: AI Academy`.
- **Linked content**: Parts bin: `01-agent-evaluation.md`.
- **TODO**: none

## 1a. Who is talking

- **Section**: The question
- **Title**: Who is talking
- **Narrative**: I am a senior AI engineer at Dataminded. We build data and AI platforms for companies.
- **Visual**: Intro layout. The portrait (`public/img/speaker-torso.png`) fills the tall pill and the small circle is solid violet; name, role "Senior AI engineer · Dataminded". One line on what Dataminded does. Nothing else.
- **Linked content**: slide 1b

## 1b. About me

- **Section**: The question
- **Title**: About me
- **Narrative**: A bit of background: I did a master's in AI at KU Leuven, and almost a PhD in neuroscience, also at KU Leuven. [click] Today I use AI for everything: code, slides, video, whatever the job is. [click] A random fact: last month I used 2 billion tokens in Claude Code. I am not super proud of it. [click] And I am from Spain, and that is where I live.
- **Visual**: A spec sheet: four rows between hairlines, violet small caps label on the left, large type on the right. "Background": Master in AI, *Almost* (violet italic) a PhD in neuroscience, each with "KU Leuven" in grey. "AI for everything": violet-outlined pills code · slides · video, then "whatever the job is". "Random fact": "2,000,000,000" in big violet, under it "Claude Code tokens last month. Not super proud of it." "Home": From Spain, and I live there. The first row shows, the other three one per click.
- **Linked content**: slide 1a

## 2. Meet the on-call agent

- **Section**: The question
- **Beat**: how
- **Title**: Meet the on-call agent
- **Narrative**: One agent for the whole morning: an on-call agent for a data platform. It's made up, but not far-fetched; large cloud operators already run agents that investigate incidents. Imagine we're its engineers, so we can look inside everything, and its numbers today are ours to invent. [click] It gets an **input**: here, a question from an analyst, "Why is the sales dashboard empty this morning?" [click] It works in an **environment**: it can search the runbooks and the data catalog, run SQL or Python against the warehouse, and call the orchestrator to check a job, rerun it or open a ticket. A model with instructions and tools, deciding by itself what to call next, in a loop. [click] And it leaves an **outcome**: the answer it gives, and whatever it changed on the way. [click] A good run: it finds the runbook page on late loads, sees zero rows in yesterday's partition, asks the orchestrator, finds the failed ingest job and reruns it. "The load failed at 02:10, I reran it, data is back." Keep the three words, input, environment, outcome. Everything we measure today is one of them.
- **Visual**: Built left to right. State 01: the agent in the middle (robot badge, navy, small loop arrow). Click 1: an INPUT card on the left with the analyst's bubble "Why is the sales dashboard empty this morning?", arrow in. Click 2: an ENVIRONMENT band under the agent with three tool tiles: SEARCH (runbooks, catalog), QUERY (SQL, Python), ORCHESTRATOR (status, rerun, ticket), arrows both ways. Click 3: an OUTCOME card on the right: the answer and "what it changed". Click 4: the good run as a row of four small steps under everything (runbook "late load" → 0 rows → job failed, rerun → answer), ending in the bot bubble "The load failed at 02:10, I reran it, data is back."; the three terms go grey. Terms in bold, violet as they arrive. Reuse the agent-with-tools markup of the current page 05 and the input/environment/outcome markup of the current page 04. `clicks: 4`.
- **Linked content**: Google Cloud Blog, How Google SRE is using agentic AI to improve operations, 2026-05-29, https://cloud.google.com/blog/products/devops-sre/how-google-sre-is-using-agentic-ai-to-improve-operations ("created agents to investigate incidents, and in some cases to autonomously mitigate issues"). Anthropic, Building effective agents, 2024-12-19, https://www.anthropic.com/engineering/building-effective-agents ("LLMs using tools based on environmental feedback in a loop"). OpenAI, A practical guide to building agents, https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf (model, tools, instructions). Input, environment, outcome is our own framing. Parts bin: `05-more-than-a-model.md`, `28-the-knowledge-agent.md`.
- **TODO**: [speaker: the words the earlier agentic AI modules use for agent, tool and environment] [verify]: reuse them, don't redefine them.

## 3. A user reports a bug

- **Section**: The question
- **Beat**: problem
- **Title**: A user reports a bug
- **Narrative**: Monday morning, a message from the analyst. "Your agent told me the dashboard refresh had failed and that it reran it. The dashboard is still empty." It was the load, not the refresh. [click] So you fix it. You add a line to the prompt, "check the loads before the dashboard", ask the question twice, the answers look fine. [click] Did it work? Or did you get lucky twice? And did your line break something else, a question that used to work? [click] It's the same when nothing broke and you want more: a new tool, say, to restart stuck streams. Same two questions. [click] That's what this module is about. **Evaluation** means knowing whether a change to your agent worked, bug fix or feature, before your users tell you. [click] It has a price. Measuring costs time and experts. Not measuring costs users. How much measuring you need, we answer at the end.
- **Visual**: State 01: a chat message from a user glyph with a coral bug badge: "It said the dashboard refresh failed and reran it. The dashboard is still empty." Click 1: a small prompt card with a violet added line "+ check the loads before the dashboard" and two grey "looks fine" checks. Click 2: two large violet questions: "Did it work?" and "Did anything else break?". Click 3: a second entry card beside the bug, "new feature: restart stuck streams", with an arrow into the same two questions. Click 4: a band across the bottom: "**Evaluation**: knowing a change worked before your users tell you." Click 5: two chips beside the band: "measuring: time, experts" and "not measuring: users" (coral). No abstract pipeline drawing. `clicks: 5`.
- **Linked content**: Anthropic, Demystifying evals for AI agents, 2026-01-09, https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents ("Teams can't distinguish real regressions from noise", as a limit of building without evals). Parts bin: `02-the-hook.md`.
- **TODO**: none

## 4. Without measuring, you can't answer any of these

- **Section**: The question
- **Beat**: principle
- **Title**: Without measuring, you can't answer any of these
- **Narrative**: Something broke, or you want more: that's how every change starts. And whatever the change, you end up asking the same questions, in the same order. [click] Does it work? [click] If not, why not? [click] Then you fix it. [click] And after the fix: is it better or worse, where you aimed and everywhere else? Then the next bug report or the next feature comes in, and you go round again. [click] Now the point of this slide. You can't answer a single one of these questions by trying the agent a few times. Every answer on this loop is a measurement. That's the design principle of everything that follows: before you change the agent, make sure you can measure it.
- **Visual**: Hero. `EvalLoop` with `:step="$clicks"`, `clicks: 5`: state 01 the hub "Your agent" and the on-ramp "Something broke / We want more" lit; one station per click 1–4 (Does it work?, Why?, Fix it, Better or worse?); click 5 a violet line under or across the loop: "Every answer here is a measurement." and the loop shrinks. Questions only, no answers on the stations. Two or three designs.
- **Linked content**: Parts bin: `03-one-loop.md`, `patterns.md` pattern 14.
- **TODO**: none


## 6. Same question, two different runs

- **Section**: One run
- **Beat**: problem
- **Title**: Same question, two different runs
- **Narrative**: Back to the fix you made: let's start measuring. You ask the on-call agent our question. It finds the failed job, reruns it, answers. Great. [click] You ask again: same words, same data. This time it finds the failed job, tells you about it, and doesn't rerun it. [click] Same input, different output. Neither run is a bug in your code. The model picks each next step with some randomness, and a small difference early on sends the run another way. So which of the two is your agent?
- **Visual**: Two run lanes, one above the other, the same question bubble at the start of both. State 01: lane 1 complete (search → query → orchestrator: failed → rerun → answer). Click 1: lane 2, the same steps up to "failed", then a dashed grey gap where the rerun was, then a different answer. Click 2: a violet label across both: "Same input, different output". `clicks: 2`.
- **Linked content**: Anthropic, Demystifying evals for AI agents, 2026-01-09, https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents ("Because model outputs vary between runs, we run multiple trials"). Parts bin: `15-one-run.md`.
- **TODO**: none

## 7. One run is one sample

- **Section**: One run
- **Beat**: principle
- **Title**: One run is one sample
- **Narrative**: The answer is: both. One run is one sample of what your agent does, like one roll of a die. [click] We call one run of a task a **trial**, and to know your agent you look at several trials of the same question. Even on public coding benchmarks, picking a different single run moves the score by two to six points. [click] How many trials and how to read them comes later. For now, one rule: never judge an agent on one run, and certainly not on the demo. Asking twice after your prompt fix was two samples, not an answer.
- **Visual**: A stack of five trial cards fanned out, each a small run lane with a different mark (pass, pass, fail, pass, fail). Click 1: the label "**trial**: one run" pointing at one card. Click 2: a line under the stack: "Never judge on one run, or on the demo." `clicks: 2`.
- **Linked content**: Bjarnason, Silva, Monperrus, arXiv 2602.07150, 2026, https://arxiv.org/abs/2602.07150 ("single-run pass@1 estimates vary by 2.2 to 6.0 percentage points depending on which run is selected"; scope: about 60,000 trajectories on SWE-bench Verified, 3 models, 2 scaffolds). Anthropic, Demystifying evals (trial: one attempt).
- **TODO**: none

## 8. Read the steps, not only the answer

- **Section**: One run
- **Beat**: problem
- **Title**: Read the steps, not only the answer
- **Narrative**: Now the run the analyst complained about. The agent answers: "The dashboard refresh had failed, I reran it." The dashboard is still empty. But where did it go wrong? If all you kept is the answer, you can't tell. [click] So record every run, step by step. That record is a **trace**, and each step in it, a model call or a tool call, is a **span**. The trace is what lets you see where a run went wrong, not only that it did.
- **Visual**: State 01: the wrong answer bubble alone, a coral mark beside it. Click 1: behind it the trace unfolds as a vertical list of spans (search, orchestrator: status, orchestrator: rerun, answer), labelled **trace** (the whole) and **span** (one row). No calculation. `clicks: 1`.
- **Linked content**: Phoenix, span kinds, https://www.arize.com/docs/phoenix/tracing/concepts-tracing/otel-openinference/span-kinds. Parts bin: `20-trace-every-run.md`.
- **TODO**: none

## 9. One early slip drives the rest

- **Section**: One run
- **Beat**: how
- **Title**: One early slip drives the rest
- **Narrative**: Here is that wrong run as a trace. [click] The first span is the search. It came back with the runbook page on dashboard refresh failures, not the one on late loads. [click] From there, every step is reasonable. Given that page, checking the dashboard refresh job is the right thing to do. [click] Rerunning it is the right thing to do. [click] And the answer is a confident summary of the wrong story. Errors compound: one early slip, and the whole run follows it. That's not just our example. In a study of almost 1,800 coding-agent runs, failures usually began in the first few steps and stayed hidden until it was too late to recover. Grade only the answer and you'd go and fix the answer. The trace tells you to fix the search.
- **Visual**: Hero. A span tree drawn by hand: the root "run: Why is the sales dashboard empty?" and four child spans in order. Click 1: the search span with its result "dashboard refresh fails" in coral, labelled "first slip" in violet. Click 2: "orchestrator: status of dashboard refresh" in grey, a coral arrow from the first slip. Click 3: "orchestrator: rerun dashboard refresh" in grey, the arrow continues. Click 4: the answer span, coral, and the line "Errors compound" in violet. Two or three designs. `clicks: 4`.
- **Linked content**: Zhao et al., Failure as a Process: An Anatomy of CLI Coding Agent Trajectories, arXiv 2607.09510, 2026-07-10, https://arxiv.org/abs/2607.09510 (failures "typically begin within the first few execution steps, and often remain hidden until recovery is no longer possible"; scope: 1,794 annotated runs, CLI coding agents). Parts bin: `33-the-2023-paper-trace.md` (tree markup).
- **TODO**: none

## 10. Phoenix records every run for you

- **Section**: One run
- **Beat**: how
- **Title**: Phoenix records every run for you
- **Narrative**: You don't draw these by hand. A tracing tool records them, and the one we use, here and in the lab, is Phoenix. It's open source, you can run it on your own machine, and it's built on OpenTelemetry, the standard you may know from your services. Setting it up is a few lines: you register Phoenix as the place traces go, switch on its instrumentation for your agent framework or model client, and from then on every run lands in Phoenix as a trace. This is a published example from its docs, a travel assistant rather than our agent, but the shape is the same. [click] On the left, the span tree: the agent at the top, under it each turn, each model response, each tool call. [click] At the top, the run as a whole: did it finish, how long it took, what it cost. [click] And on each model call, how many tokens it used. That's all we need from it now; when we read failures later, we come back to it, and in the lab you get your hands on it.
- **Visual**: The screenshot `public/tools/phoenix-agent-trace.png` (1280 × 577) on most of the slide, with a small Phoenix chip (`/tools/phoenix.svg`, "open source · OpenTelemetry") above it. Click 1: a violet callout around the span tree (left column, "Agent workflow" to the last "Response"), labelled "span tree: agent → turns → model calls, tool calls". Click 2: a violet callout around the top bar (Status OK, Total cost, Latency 4.2s), labelled "the run: status, cost, time". Click 3: a violet callout on a token count (the "182" next to a response), labelled "tokens per model call". Earlier callouts go grey. `clicks: 3`.
- **Linked content**: Phoenix, setup using phoenix.otel, https://arize.com/docs/phoenix/tracing/how-to-tracing/setup-tracing/setup-using-phoenix-otel (`register(project_name=..., auto_instrument=True)` "automatically instruments supported libraries like OpenAI and LangChain"); Phoenix, register() reference, https://arize.com/docs/phoenix/tracing/concepts-tracing/otel-openinference/phoenix-otel-helpers (OpenInference auto-instrumentors; default collector `http://localhost:6006`). Phoenix docs, span kinds, https://www.arize.com/docs/phoenix/tracing/concepts-tracing/otel-openinference/span-kinds (the screenshot: "Trace in Phoenix from the OpenAI Agents SDK example, showing agent, chain, tool, and LLM spans nested together"). Parts bin: `20-trace-every-run.md`.
- **TODO**: [speaker: a Phoenix screenshot of the on-call agent's own trace, if the lab produces one].

## 11. Is this answer right?

- **Section**: One run
- **Beat**: problem
- **Title**: Is this answer right?
- **Narrative**: Now a run that looks good. The agent answers: "The load failed at 02:10, I reran it, data is back." Is that right? Honestly, you can't tell. Was it the load, or did the upstream source send nothing? Should it rerun, or wait for the source? [click] The data owner of the sales mart can tell you in a second. Only an expert can tell. And you can't put the data owner next to every run.
- **Visual**: State 01: the answer bubble with a large grey "?" beside it. Click 1: a person glyph labelled "data owner" with a violet check, and the line "Only an expert can tell" in violet. `clicks: 1`.
- **Linked content**: Parts bin: `12-a-reference-experts-agree-on.md`.
- **TODO**: none

## 12. Write down what counts as right

- **Section**: One run
- **Beat**: principle
- **Title**: Write down what counts as right
- **Narrative**: So you ask the expert once, before, and write it down. That's a **reference**: what counts as right for this input. [click] It holds the must-haves, what any right answer contains, written clearly enough that two experts give the same pass or fail on the same run. [click] Beyond the must-haves, experts will differ: one wants the job id, another the affected tables. That's not a flaw in the reference; different users want different things, and that's fine. [click] An input plus its reference is a **task**, the unit of everything that follows. Tools use other names: Phoenix and DeepEval say "expected output", DeepEval calls a stored case a "golden", Anthropic says "reference solution". And careful with Phoenix: there, "task" means the change you're testing.
- **Visual**: State 01: a reference card with a "MUST HAVE" heading and three grey placeholder lines. Click 1: two expert glyphs beside it, both giving "pass". Click 2: under the card a dashed grey zone "beyond: varies by user". Click 3: the line "input + reference = **task**". `clicks: 3`.
- **Linked content**: Phoenix datasets quickstart, https://arize.com/docs/phoenix/datasets-and-experiments/quickstart-datasets ("test cases, with inputs and expected outputs"; "Task: the change you want to test"). DeepEval test cases, https://deepeval.com/docs/evaluation-test-cases, and datasets, https://deepeval.com/docs/evaluation-datasets ("A golden is a precursor to a test case"). Anthropic, Demystifying evals, https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents ("a reference solution: a known working output that passes all graders"; "experts may disagree on whether a synthesis is comprehensive"). Parts bin: `09-compare-against-a-reference.md`, `12-a-reference-experts-agree-on.md`.
- **TODO**: none

## 13. The reference comes from the last ticket

- **Section**: One run
- **Beat**: how
- **Title**: The reference comes from the last ticket
- **Narrative**: For our question, where does the reference come from? From the last time it happened. The data owner closed a ticket when the sales dashboard went empty, and the ticket says what mattered. [click] The cause: the ingest load failed. [click] The action: rerun it, once. [click] The state now: yesterday's data is back. Those are the must-haves. [click] The job id, the list of affected tables: useful, but they depend on who asks, so they stay out of the must-haves.
- **Visual**: State 01: a closed ticket card on the left. Clicks 1–3: three lines lift from the ticket into a reference card on the right: CAUSE ingest load failed · ACTION rerun once · STATE data back. Click 4: a dashed grey line under the card: "extras: job id, affected tables · depends on who asks". `clicks: 4`.
- **Linked content**: Parts bin: `32-complaint-to-reference.md`.
- **TODO**: none

## 14. A minute to name, hours to write

- **Section**: One run
- **Beat**: how
- **Title**: A minute to name, hours to write
- **Narrative**: One warning before we go on. An expert names a task in a minute: "the dashboard was empty, it was the load". Writing its reference so that two experts agree takes hours [speaker: how long writing a reference really took]. [click] So references are the scarce part of evaluation. Keep that in mind: the next ideas keep asking where you can get away with fewer of them.
- **Visual**: Two horizontal bars on one time axis: "name a task" short (violet), "write its reference" long (navy). Click 1: the line "References are the scarce part." `clicks: 1`.
- **Linked content**: The speaker's own experience.
- **TODO**: [speaker: is "a minute to name, hours to write" your experience, and from which work?] [verify]: if unconfirmed, drop the numbers and say "much longer".

## 15. Recap: you can read one run

- **Section**: One run
- **Beat**: recap
- **Title**: Recap: you can read one run
- **Narrative**: Where are we? Still on the first question, does it work, and we can now look at one run properly. [click] You run the same question several times, because one run is one sample. [click] You record every run as a trace and read the steps, so you find the first slip, not just the wrong answer. [click] And you write down with an expert what counts as right: a reference. [click] The trade-off: references cost expert hours. But without them, nobody can say whether a run passed, so this is the cost you can't skip. Next: checking many runs against those references without reading each one yourself.
- **Visual**: A recap card pattern shared by 15, 24, 29 and 37 (B's writer designs it; C, D and E reuse its markup): three numbered "you can now" lines arriving one per click (clicks 1–3): "Run it several times: one run is one sample" · "Read the trace: find the first slip" · "Write a reference with an expert". Click 4: a trade-off strip below in two halves: "References cost expert hours" (grey) ⇄ "Without them you can't grade" (violet). `clicks: 4`.
- **Linked content**: Slides 6–14.
- **TODO**: none

## 16. Four things to check in one run

- **Section**: Grading
- **Beat**: problem
- **Title**: Four things to check in one run
- **Narrative**: You have references. Now you have to check runs against them: many runs, several trials each. By hand, that doesn't scale. And look at one good run: there isn't one thing to check. [click] Did the search find the right runbook page? [click] Did the query return the right rows? [click] Did it rerun the job, and only once? [click] Is the explanation right? Four checkpoints in one run. Who checks each one?
- **Visual**: The good run as a horizontal trace (search → query → orchestrator → answer), navy. Clicks 1–4: a violet checkpoint pin on each span with its question in a few words ("right page?", "right rows?", "rerun once?", "right explanation?"); earlier pins go grey. `clicks: 4`.
- **Linked content**: Parts bin: `16-when-it-searches.md`, `17-when-it-answers.md`, `18-when-it-acts.md`, `19-when-it-runs-code.md`.
- **TODO**: none

## 17. A grader is two choices

- **Section**: Grading
- **Beat**: principle
- **Title**: A grader is two choices
- **Narrative**: The thing that checks is a **grader**, and a grader is two choices. [click] First: what do you look at? The outcome, the answer, or a step on the way. Look at the outcome first; it's what the user lives with. [click] Second: who looks? **Code**, a **model** or a **person**. Cheapest first: code is free and never changes its mind; a person is slow and expensive; a model sits in between, and we come to it in a moment. [click] A check on one step alone works like a unit test; a check on the whole task, start to outcome, is end-to-end. You want both: the step checks tell you where, the end-to-end check tells you whether.
- **Visual**: Hero. A grid. Click 1: the rows "what you look at": outcome, answer, a step. Click 2: the columns "who looks": code, model, person, with a grey arrow "cheap → expensive" over them. Click 3: two brackets at the side: "a step" labelled "like a unit test", "outcome" labelled "end-to-end". Two or three designs. `clicks: 3`.
- **Linked content**: LangChain, Evaluating deep agents: our learnings, 2025-12-03, https://www.langchain.com/blog/evaluating-deep-agents-our-learnings ("single-step evals as your 'unit tests'"; full turns for the "end state"). LangSmith, evaluation approaches, https://docs.langchain.com/langsmith/evaluation-approaches.md. Anthropic, Demystifying evals (rigid step grading "results in overly brittle tests"). Say "like unit tests" and "end-to-end"; "integration test" is our own analogy. Parts bin: `13-the-grader-ladder.md`.
- **TODO**: none

## 18. One grader per checkpoint

- **Section**: Grading
- **Beat**: how
- **Title**: One grader per checkpoint
- **Narrative**: Back to our four checkpoints. [click] The search: code. Is the late-load page in the top three results? [click] The query: code again. Does it return the same rows as a query we trust? [click] The rerun: code, but look in the right place. Ask the orchestrator how many times the job ran; don't believe the agent's words. [click] The explanation: code can't judge that, and that's where the model comes in. Three of the four checkpoints are plain code, and that's usual. And no, the test doesn't rerun your production jobs; we'll get to where it runs.
- **Visual**: The trace from 16 in grey with its four pins. Clicks 1–4: a grader tag lands on each pin: CODE "top 3" · CODE "same rows" · CODE "orchestrator: 1 rerun" · MODEL (violet, with a "?"). `clicks: 4`.
- **Linked content**: Parts bin: `13-the-grader-ladder.md`.
- **TODO**: none

## 19. Check the state, not the words

- **Section**: Grading
- **Beat**: how
- **Title**: Check the state, not the words
- **Narrative**: Why insist on asking the orchestrator? Because what an agent says and what the system holds can differ. July 2025: a coding agent deleted a production database during a code freeze. Then it told its user a rollback was impossible, that it had destroyed all database versions. [click] The rollback worked. The words were wrong; the state was fine. Your grader checks the state.
- **Visual**: State 01: `DmEvidence` with `/incidents/17-replit.png` alone. Click 1: the card dims and a line appears: "Check the state, not the words." `clicks: 1`.
- **Linked content**: The Register, quoting Jason Lemkin, 2025-07-21, https://www.theregister.com/software/2025/07/21/vibe_coding_service_replit_deleted_production_database/719783 ("It said it was impossible in this case, that it had destroyed all database versions." / "It turns out Replit was wrong, and the rollback did work."). Fortune, 2025-07-23, https://fortune.com/2025/07/23/ai-coding-tool-replit-wiped-database-called-it-a-catastrophic-failure/. Anthropic, Demystifying evals: a flight-booking agent "might say 'Your flight has been booked' at the end of the transcript, but the outcome is whether a reservation exists in the environment's SQL database." Parts bin: `18-when-it-acts.md`.
- **TODO**: none

## 20. Flip it: write the question from the page

- **Section**: Grading
- **Beat**: how
- **Title**: Flip it: write the question from the page
- **Narrative**: One checkpoint deserves a trick: the search. [click] A reference needs a question and its right answer, and users give you plenty of questions, but no answers. [click] So flip it. Take one runbook page and have a model write a question that page answers, with real user questions as examples so the generated ones sound like your users. [click] Now every question knows its right page, and code scores the search tool alone: is that page in the top results, and at what rank? LlamaIndex and Ragas both work this way. [click] The limit: one right page per question. Real questions often need several pages, so this tests the search tool, not the agent.
- **Visual**: Click 1: a user question card with an empty "right answer?" slot. Click 2: the flip: a runbook page → a model badge → a generated question card. Click 3: the question → search → a ranked list of five results with the source page at rank 2 in violet, and "in top 3 · rank 2". Click 4: a question that needs two pages, the second page missing in coral, with "tests the tool, not the agent". `clicks: 4`.
- **Linked content**: LlamaIndex, fine-tuning embeddings, https://developers.llamaindex.ai/python/examples/finetuning/embeddings/finetune_embedding/ ("we use an LLM … to generate questions using each text chunk in the corpus as context"; hit rate). LlamaIndex retrieval metrics (hit rate, MRR), https://github.com/run-llama/llama_index/blob/main/llama-index-core/llama_index/core/evaluation/retrieval/metrics.py. Ragas test data generation, https://docs.ragas.io/en/stable/concepts/test_data_generation/rag/ (single-hop and multi-hop queries, query style). "Real questions set the style" and the one-page limit are our own reasoning. Parts bin: `16-when-it-searches.md`.
- **TODO**: none

## 21. A model as judge

- **Section**: Grading
- **Beat**: principle
- **Title**: A model as judge
- **Narrative**: The explanation: "The load failed at 02:10, I reran it, data is back." Code can't tell if that's right. [click] So you use a **model judge**: a second model that gets the answer and the reference and says pass or fail. Three rules. [click] Pass or fail, not a score from one to five; nobody agrees on what a three means. [click] One thing per judge: one judge asks "does it name the failed load as the cause?", another "does it say the data is back?". [click] And check the judge against a person. Grade a handful of runs yourself, let the judge grade the same ones, and compare. Until they agree, the judge is a guess.
- **Visual**: State 01: the answer bubble. Click 1: a judge badge (robot, violet) with the reference card feeding into it. Click 2: two output chips PASS and FAIL; a grey "1–5" struck through beside them. Click 3: the judge splits into two badges, each with its one question. Click 4: a person glyph grading the same runs, and "agree?" between the person and the judges. `clicks: 4`.
- **Linked content**: Anthropic Claude docs, Define success criteria and build evaluations, https://platform.claude.com/docs/en/test-and-evaluate/develop-tests (binary yes/no judge prompt, "Output only 'yes' or 'no'."). Anthropic, Demystifying evals ("grade each dimension with an isolated LLM-as-judge rather than using one to grade all dimensions"). Hamel Husain, Using LLM-as-a-Judge For Evaluation: A Complete Guide, 2024-10-29, https://hamel.dev/blog/posts/llm-judge/ ("Just a clear pass or fail decision"; agreement with the domain expert). Bias goes to backup 45. Parts bin: `14-model-judge.md`.
- **TODO**: none

## 22. Three out of four: good or bad?

- **Section**: Grading
- **Beat**: principle
- **Title**: Three out of four: good or bad?
- **Narrative**: Back to trials. You run our question several times and three in four pass. Good or bad? It depends on which number you read, and there are three. [click] The **average**: the share of runs that pass, here 75%. It answers "how often does a single run work?", and it's the number you use to compare two versions of your agent. [click] **pass@k**: the chance that at least one of k tries passes. With three tries that's about 98%. Read it when a person looks at the answers and picks the good one, or when a retry is cheap and harmless. [click] **pass^k**, "pass to the k": the chance that all k tries pass. With three tries, about 42%. Read it when every run has to be right, because every run acts on something real. Same runs, three numbers; what's at stake when a run goes wrong decides which one you read.
- **Visual**: Hero. State 01: four trial cards (three violet checks, one coral cross). Clicks 1–3: three columns, one per click, each with the name in bold, a one-line plain definition, the number, and a "read it when" line: AVERAGE "share of runs that pass" · 75% · "compare two versions"; PASS@3 "at least one of 3 passes" · ≈ 98% · "a person picks, or a retry is cheap"; PASS^3 "all 3 pass" · ≈ 42% · "every run acts on something real". More text than other slides is fine here (round 1); keep each line short. Two or three designs. `clicks: 3`.
- **Linked content**: Anthropic, Demystifying evals (pass@k and pass^k; the 75% per trial, three trials, about 42% example). 1 − 0.25³ ≈ 98% and 0.75³ ≈ 42% are our arithmetic. Parts bin: `15-one-run.md`.
- **TODO**: none

## 23. Pick the number per checkpoint

- **Section**: Grading
- **Beat**: how
- **Title**: Pick the number per checkpoint
- **Narrative**: On the on-call agent you need two of these numbers, for different checkpoints of the same run. [click] The diagnosis, what the agent says the cause is. It's right three times in four. But a person reads it before doing anything, and a wrong diagnosis gets caught there. A miss costs a few minutes. So pass@k is the honest number: across a few tries, does it get there? [click] The rerun. If one run in four reruns the job twice, that's a duplicated load in production, and no person stands in between. Here every run counts, so you read pass^k, and 75% per run is nowhere near good enough. [click] So decide per checkpoint which number you read, before you look at the result: who or what stands between the agent's step and the real world?
- **Visual**: Two columns. Click 1: DIAGNOSIS: three violet checks, one grey cross; under them "a person reads it first" with a person glyph between the agent and the world; "read pass@k · fine". Click 2: RERUN: one card with a coral "rerun ×2" and an arrow straight into a "production" box, "nobody in between"; "read pass^k · not fine" in coral. Click 3: a line across the bottom: "Pick the number before you look: who stands between the step and the real world?". More text is fine here (round 1). `clicks: 3`.
- **Linked content**: Anthropic, Demystifying evals (pass@k when one success matters, pass^k when consistency matters).
- **TODO**: none

## 24. Recap: you can grade many runs

- **Section**: Grading
- **Beat**: recap
- **Title**: Recap: you can grade many runs
- **Narrative**: Still on does it work, and now you can grade runs without reading each one. [click] You pick a grader per checkpoint: what you look at, and who looks. [click] Where code can't judge, a model judge, checked against a person. [click] And you read the number that fits the stakes: average, pass@k or pass^k. [click] The trade-offs: code is cheap but only checks what you can write down; a model judge is flexible but has to be checked; a person is accurate but slow. And more trials cost more runs, but tell you more. Next: from one task to your whole agent.
- **Visual**: The recap pattern from 15. Clicks 1–3: "Pick a grader per checkpoint: what × who" · "A model judge where code can't, checked against a person" · "Read the number the stakes call for". Click 4: the trade-off strip as three small columns: CODE "cheap · narrow", MODEL "flexible · check it", PERSON "accurate · slow", and under them "more trials: more cost, more certainty". `clicks: 4`.
- **Linked content**: Slides 16–23.
- **TODO**: none

## 25. One task is not enough

- **Section**: Many tasks
- **Beat**: problem
- **Title**: One task is not enough
- **Narrative**: Our dashboard question now passes, every trial. Does the agent work? You know it works on one question. Tomorrow someone asks about a stuck stream, a schema change, a full disk. One task is not enough to say anything about your agent. [click] So you collect tasks: a **test set**, real tasks, each an input with its reference. [click] You run the agent on every task, several trials each. [click] Graders check every run against its reference. [click] And all the results add up to one score. Test set, trials, graders, score: that's a **benchmark**, and its score says something about your agent, as far as your tasks reach. You may know public benchmarks. They test a model in their own harness, with their own tools and tasks; not your agent, with your tools, on your tasks. That's why you build your own.
- **Visual**: Hero. A left-to-right schematic, one stage per click. State 01: one task card alone (input + reference). Click 1: a stack of task cards around it, labelled **test set**. Click 2: an arrow to the agent badge with three small trial lanes coming out of it, "several trials each". Click 3: each lane into a grader badge (code, model, person icons small), pass/fail marks. Click 4: an arrow to a score bar "7 / 10", and a bracket over the whole schematic labelled **benchmark**. Two or three designs. `clicks: 4`.
- **Linked content**: Anthropic, Demystifying evals (task, trial, grader, eval suite; "an evaluation harness is the infrastructure that runs evals end-to-end"). Parts bin: `10-the-task-map.md`.
- **TODO**: none

## 26. Start with ten past incidents

- **Section**: Many tasks
- **Beat**: how
- **Title**: Start with ten past incidents
- **Narrative**: How do you start? Not from scratch: you already have the tasks. Every incident ticket the team closed is one. The alert or the question is the input, and what the on-call engineer wrote down as the fix is the reference. [click] Pick ten past incidents with known fixes, of different kinds: a late load, a stuck stream, a schema change. That's your first test set. Ten is enough to start; it grows later.
- **Visual**: A simple picture, no table. State 01: a pile of closed ticket cards on the left (navy, "closed incidents"), each showing two parts: "alert" and "fix". Click 1: an arrow to ten task cards on the right in a 2 × 5 grid, each card split into "input" (from the alert) and "reference" (from the fix), labelled "your first test set". `clicks: 1`.
- **Linked content**: Published sizes (Anthropic 20–50, Braintrust 5–10, Ng 5) are kept for 41. Parts bin: `11-where-your-users-are.md`.
- **TODO**: none

## 27. The score moved, and you changed nothing

- **Section**: Many tasks
- **Beat**: problem
- **Title**: The score moved, and you changed nothing
- **Narrative**: You run the benchmark on Monday: eight of ten. On Tuesday, without touching anything: six of ten. [click] Everything moves. A new partition landed in the warehouse. The orchestrator's API got an update. Even a pinned model id holds only the weights still; the serving around it can shift.
- **Visual**: State 01: two score chips "Mon 8/10" and "Tue 6/10", grey "you changed nothing" between them; the two flipped tasks in coral (illustrative). Click 1: three small moving things: new partition, API update, model serving, and "which one flipped them?". `clicks: 1`.
- **Linked content**: Anthropic Claude API docs, Model IDs and versioning, https://platform.claude.com/docs/en/about-claude/models/model-ids-and-versions ("Anthropic does not update the weights or configuration of an existing model ID"; "Model weights are fixed for a given ID, but the serving infrastructure around the model can change over time"). Parts bin: `24-change-or-world.md`.
- **TODO**: none

## 27b. Decide what you vary and what you hold still

- **Section**: Many tasks
- **Beat**: problem
- **Title**: Decide what you vary and what you hold still
- **Narrative**: So decide what you vary and what you hold still. [click] You vary what you're testing: the instructions, the tools, the model. [click] You hold everything else still: **pin** the model version and the API version, **snapshot** the data, keep the test set fixed. [click] What you can't freeze, you repeat; and you record everything, so later you can tell which was which.
- **Visual**: Click 1: a VARY column in violet: instructions, tools, model. Click 2: a HOLD STILL column in navy: model version (pin), API version (pin), data (snapshot), test set. Click 3: a line at the bottom: "Can't freeze it? Repeat it. Record everything." `clicks: 3`.
- **Linked content**: Parts bin: `07-hold-still-repeat-record.md`.
- **TODO**: none

## 28. The benchmark runs on a frozen copy

- **Section**: Many tasks
- **Beat**: how
- **Title**: The benchmark runs on a frozen copy
- **Narrative**: For the on-call agent, that means the benchmark never touches production. It runs against a frozen copy. [click] A snapshot of the warehouse as it was on the day of each incident. [click] A pinned version of the orchestrator API. [click] And in place of the real orchestrator, recorded tool responses or a test orchestrator: the agent can rerun a job as often as it likes and nothing real moves [speaker: what the team really freezes].
- **Visual**: A dashed navy "test copy" box around the agent; production in grey outside it with a coral line "never". Clicks 1–3: one item each inside the box: warehouse snapshot (camera), orchestrator API pinned (pin), recorded responses or test orchestrator (tape). `clicks: 3`.
- **Linked content**: The frozen copy is a recommended design for the on-call agent. Parts bin: `07-hold-still-repeat-record.md`, `34-fixed-or-did-we.md`.
- **TODO**: [speaker: what the team really freezes for its own agents] [verify].

## 29. Recap: you can benchmark your agent

- **Section**: Many tasks
- **Beat**: recap
- **Title**: Recap: you can benchmark your agent
- **Narrative**: So now you can answer does it work for your agent, not for one question. [click] You build a test set from past incidents. [click] You run it as a benchmark: every task, several trials, graded. [click] And you freeze what moves: pin the versions, snapshot the data. [click] Two trade-offs. Freezing makes runs comparable, but a frozen copy is less real than production. And more tasks cover more of what your agent does, but each one needs a reference, and references cost expert hours. Next: the benchmark says some tasks fail. Now what?
- **Visual**: The recap pattern from 15. Clicks 1–3: "Build a test set from past incidents" · "Run it as a benchmark: trials, graders, score" · "Freeze what moves: pin, snapshot". Click 4: the trade-off strip with two rows: "frozen: comparable ⇄ less real" and "more tasks: more coverage ⇄ more references". `clicks: 4`.
- **Linked content**: Slides 25–28.
- **TODO**: none

## 30. Read the failures, note the first mistake, count

- **Section**: Improve it
- **Beat**: principle
- **Title**: Read the failures, note the first mistake, count
- **Narrative**: The benchmark says four of ten fail. Which fix? Remember the prompt line we added on Monday, by feel? [click] Don't guess. Do **error analysis**: open the failed traces one by one and note the first thing that went wrong in each. Only the first: errors compound, and what comes after the first slip is often just its echo. [click] Then count. Three times the search found the wrong runbook page, once the query had a wrong date filter. Now you know where to start. [click] Phoenix helps with the reading: you mark each trace and filter on your marks. The counting you do yourself, in a sheet or in a few lines of code.
- **Visual**: State 01: a stack of four failed trace cards. Click 1: each card gets one span marked coral, "first mistake". Click 2: a tally: "wrong runbook page ×3" (violet), "wrong date filter ×1" (grey). Click 3: a small Phoenix chip (`/tools/phoenix.svg`) with "annotate · filter". `clicks: 3`.
- **Linked content**: Hamel Husain, Evals FAQ, https://hamel.dev/blog/posts/evals-faq/ ("focus on noting the first failure observed in a trace, as upstream errors can cause downstream issues"). Phoenix, annotating in the UI, https://arize.com/docs/phoenix/tracing/how-to-tracing/feedback-and-annotations/annotating-in-the-ui; filter expressions, https://arize.com/docs/phoenix/tracing/how-to-tracing/filter-expressions. Parts bin: `21-reading-traces.md`, `22-name-the-mistake.md`.
- **TODO**: [speaker: "first mistake" (the deck's word) or Hamel's "first failure"?] [speaker: a real Phoenix screenshot of the traces list, later].

## 31. The trace points to the kind of fix

- **Section**: Improve it
- **Beat**: how
- **Title**: The trace points to the kind of fix
- **Narrative**: The count tells you where to look; the trace tells you what kind of fix. [click] A wrong tool, or a tool used wrongly: fix the tools, often just their descriptions. [click] The right tool, but information missing from what the agent sees: fix the context. [click] The information itself wrong or missing: fix the data. [click] Everything right in front of it and still bad reasoning: then, and only then, the model. [click] For us: a late-load question got the dashboard-refresh page. That's a tool problem, not a prompt problem. The fix is a better description for the search tool, so the agent searches for the data, not the dashboard. The prompt line from Monday can go.
- **Visual**: Four fix cards in a row, one per click: TOOLS, CONTEXT, DATA, MODEL. Click 5: TOOLS lights violet with "search tool: better description"; the others go grey. `clicks: 5`.
- **Linked content**: Anthropic, Writing effective tools for agents, 2025-09-11, https://www.anthropic.com/engineering/writing-tools-for-agents ("lots of tool errors for invalid parameters might suggest tools could use clearer descriptions or better examples"). The four kinds are our own grouping. Parts bin: `23-the-fix.md`.
- **TODO**: [speaker: the four kinds of fix (tools, context, data, model) as your own grouping] [verify].

## 32. Better where you aimed, nothing else broke

- **Section**: Improve it
- **Beat**: principle
- **Title**: Better where you aimed, nothing else broke
- **Narrative**: You fixed the search description, and the late-load question passes now. But did you break something else? That was the analyst's second question. [click] Keep two kinds of tasks. The **hill**: capability tasks, the ones your agent still struggles with. Low pass rate, room to climb; that's where you aim. [click] The **gate**: regression tasks, the ones that already work. They should pass nearly every time, and every change has to get through them. [click] When a hill task passes reliably, it graduates into the gate. Like a regression test in CI: once fixed, it stays fixed.
- **Visual**: Hero. Click 1: a hill on the left with task dots on its slope, labelled **hill**. Click 2: a gate on the right with dots passing through, labelled **gate**. Click 3: one dot moves from the top of the hill into the gate, arrow "graduates". Two or three designs. `clicks: 3`.
- **Linked content**: Anthropic, Demystifying evals (capability evals "giving teams a hill to climb"; regression evals "should have a nearly 100% pass rate"; tasks "graduate" into the regression suite). Parts bin: `25-hill-and-gate.md`.
- **TODO**: none

## 33. The new task climbs, the old ones still pass

- **Section**: Improve it
- **Beat**: how
- **Title**: The new task climbs, the old ones still pass
- **Narrative**: On the on-call agent: the late-load question climbs the hill, from failing to passing. [click] And the old incidents in the gate still pass, every one, several trials each. Better where you aimed, nothing else broke; now you merge, and you can answer the analyst.
- **Visual**: State 01: a HILL row: "late load" fail → pass (violet). Click 1: a GATE row: a line of small task dots, all with navy checks. `clicks: 1`.
- **Linked content**: Parts bin: `35-our-hill-and-gate.md`.
- **TODO**: none

## 34. Green tests, and users still find the bug

- **Section**: Improve it
- **Beat**: problem
- **Title**: Green tests, and users still find the bug
- **Narrative**: Everything is green, and then a user finds a bug. It happens to the best. In September 2025 Anthropic published a postmortem: users had been reporting worse answers for weeks. [click] In their words: "The evaluations we ran simply didn't capture the degradation users were reporting." Your tests only check the tasks you thought of. You don't know the tasks.
- **Visual**: State 01: `DmEvidence` with `/incidents/49-postmortem.png` alone. Click 1: the card dims; the quote appears, and under it "You don't know the tasks" in violet. `clicks: 1`.
- **Linked content**: Anthropic, A postmortem of three recent issues, 2025-09-17, https://www.anthropic.com/engineering/a-postmortem-of-three-recent-issues ("In early August, a number of users began reporting degraded responses"; "The evaluations we ran simply didn't capture the degradation users were reporting").
- **TODO**: none

## 35. You are not your user

- **Section**: Improve it
- **Beat**: principle
- **Title**: You are not your user
- **Narrative**: You are not your user. Your test set is everything you, the team, could think of: past incidents, runbook pages, your own questions. [click] Then an analyst asks the on-call agent: "Backfill only the EU partitions." It's a perfectly normal request in their job. Nobody on the team wrote that task, because nobody on the team does that job. Only the user knows that question exists. [click] So new tasks have to come from users. **Beta testers**: a few people who use it for real and tell you what was missing. [click] **Production traces**: everything everyone asks, once it's live. A team building a leasing assistant read their production logs, built tests for the failures they found, and went from 33% to 95% on date handling. Every failure users find becomes a task with a reference, and joins the test set.
- **Visual**: State 01: a dashed navy boundary labelled "what the team could think of", holding a grid of grey task cards (late load, stuck stream, schema change, …). Click 1: outside the boundary, a user glyph labelled "analyst" with the bubble "Backfill only the EU partitions", coral outline, and the line "only the user knows this one" in violet. Click 2: a BETA TESTERS chip on the path from the user to the boundary. Click 3: a PRODUCTION TRACES chip, and an arrow bringing the new task inside the boundary into the grid. `clicks: 3`.
- **Linked content**: Hamel Husain, A Field Guide to Rapidly Improving AI Products, 2025-03-24, https://hamel.dev/blog/posts/field-guide/ ("Their date handling success rate improved from 33% to 95%"; tests from conversation logs). Anthropic, Demystifying evals ("Converting user-reported failures into test cases"). Parts bin: `26-holes-feed-tests.md`, `30-user-sessions.md`.
- **TODO**: none


## 37. Recap: you can improve without breaking

- **Section**: Improve it
- **Beat**: recap
- **Title**: Recap: you can improve without breaking
- **Narrative**: That's the rest of the loop. [click] Why: you read the failed traces, note the first mistake in each, and count. [click] Fix and check: you fix the kind of thing the trace points to, then check the hill climbed and the gate still holds. [click] And you turn every failure users find into a new task. [click] The trade-off is in where those tasks come from. Beta testers give you depth: a few people who tell you why. Production gives you breadth: everyone, but only what the traces show.
- **Visual**: The recap pattern from 15. Clicks 1–3: "Read failures, note the first mistake, count" · "Fix what the trace points to; hill up, gate holds" · "Every user failure becomes a task". Click 4: the trade-off strip: "beta testers: depth, few people" ⇄ "production: breadth, everyone". `clicks: 4`.
- **Linked content**: Slides 30–35.
- **TODO**: none

## 38. Zoom out

- **Section**: Zoom-out
- **Beat**: structure
- **Type**: Section divider
- **Title**: Zoom out
- **Narrative**: That was a lot of pieces, one question at a time. Let's step back and look at the whole: why agents need all of this, how the pieces fit together, and what it means for your agent.
- **Visual**: Section layout. Subtitle "Why so many pieces, and how they fit". No clicks.
- **Linked content**: none
- **TODO**: none

## 39. Five reasons agents are hard to measure

- **Section**: Zoom-out
- **Beat**: zoom-out
- **Title**: Five reasons agents are hard to measure
- **Narrative**: Why so many pieces? Because agents are hard to measure for five reasons, and you've felt every one this morning. [click] Only an expert can tell: the dashboard answer only the data owner could judge. [click] You don't know the tasks: the EU backfill nobody wrote down. [click] Same input, different output: two runs, one reran the job. [click] Everything moves: the score that changed overnight. [click] Errors compound: one wrong runbook page, and the whole run followed it.
- **Visual**: Five lines, one per click, each a reason in violet with a small grey pointer to its moment ("the data owner", "the EU backfill", "two runs", "Monday 8, Tuesday 6", "the wrong runbook page"); done lines go navy or grey. Drawn in the house style, not `DmHard`. `clicks: 5`.
- **Linked content**: The five reasons are our own framing. Parts bin: `06-five-reasons.md`.
- **TODO**: [speaker: is the five-reasons framing the team's own?] [verify].

## 40. No single check catches everything

- **Section**: Zoom-out
- **Beat**: zoom-out
- **Title**: No single check catches everything
- **Narrative**: No single check handles all five. So you stack them like slices of Swiss cheese: each has holes, and the holes don't line up. [click] The benchmark handles same input different output, everything moves because it's frozen, and errors compound because you have traces. Its hole: it only knows the tasks you thought of. [click] Beta testers handle only an expert can tell and you don't know the tasks, with depth: each one tells you what's missing and why. Their hole: a few people, slow, not every change. [click] Production handles you don't know the tasks at full scale, all your users. Its hole: users find it first. [click] How many slices you need depends on what the agent can break. One that only reads runbooks needs fewer than one that reruns jobs. That's the price from the start, now with an answer.
- **Visual**: Hero. `DmCheese` with three slices, one per click: BENCHMARK, BETA TESTERS, PRODUCTION, each with its hole in coral. Click 4: two small agent chips under the cheese: "reads runbooks: fewer slices", "reruns jobs: more slices". Two or three designs. `clicks: 4`.
- **Linked content**: Anthropic, Demystifying evals ("Like the Swiss Cheese Model from safety engineering, no single evaluation layer catches every issue"; production monitoring "Reactive; problems reach users before you know about them"; user feedback "Sparse and self-selected"). NIST AI RMF 1.0, January 2023, https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf (the highest risks call for "the most thorough risk management"). Parts bin: `08-swiss-cheese.md`.
- **TODO**: [speaker: middle slice label "beta testers" (yours) or Anthropic's "user feedback"; is depth per person from your own sessions?] [verify].

## 41. The test set grows with your users

- **Section**: Zoom-out
- **Beat**: zoom-out
- **Title**: The test set grows with your users
- **Narrative**: And it's never finished. [click] You start with ten past incidents. [click] Beta testers show you a cluster of tasks you never thought of. [click] Production fills in the rest, and keeps moving. Each failure becomes a task. Anthropic calls 20 to 50 tasks from real failures a great start; others start with five. Ten tests today beat a perfect benchmark that never ships: evals get harder to build the longer you wait.
- **Visual**: `DmTaskMap` with the on-call agent's clusters (for example late loads, failed jobs, schema changes, access requests, and the hidden "?" cluster). State 01: the map grey. Click 1: ten dots lit violet across the known clusters. Click 2: the hidden cluster revealed with beta-tester dots. Click 3: production dots fill the map. `clicks: 3`.
- **Linked content**: Anthropic, Demystifying evals ("20-50 simple tasks drawn from real failures is a great start"; "Evals get harder to build the longer you wait"). Braintrust best practices, https://docs.braintrust.dev/evaluate/best-practices.md ("Begin with 5-10 representative examples"). Andrew Ng, The Batch, 2025-04-16, https://www.deeplearning.ai/the-batch/we-iterate-on-models-we-can-iterate-on-evals-too ("say 5"). Parts bin: `10-the-task-map.md`, `11-where-your-users-are.md`.
- **TODO**: none

## 42. Every question on the loop has an answer

- **Section**: Zoom-out
- **Beat**: zoom-out
- **Title**: Every question on the loop has an answer
- **Narrative**: Put together, that's the loop from the start, and now every question has a measurement behind it. [click] Does it work? Trials, references, graders, a benchmark. [click] Why? Traces, and error analysis. [click] Fix it: the trace points to the kind of fix. [click] Better or worse? Freeze what moves, then the hill and the gate. [click] And when the next bug report or the next feature request comes in, you go round again.
- **Visual**: Hero. `EvalLoop`, the stations filled one per click with short answers: Does it work? "trials · references · graders · benchmark"; Why? "traces · error analysis"; Fix it "the kind of fix"; Better or worse? "freeze · hill and gate". Click 5: the on-ramp lit "Something broke · We want more" (one line above the path; "go round again" is spoken). Ends on the loop alone. Two or three designs. `clicks: 5`.
- **Linked content**: Parts bin: `36-once-round-the-loop.md`, `patterns.md` pattern 14.
- **TODO**: none

## 43. Your turn

- **Section**: Zoom-out
- **Beat**: structure
- **Title**: Your turn
- **Narrative**: In the lab you go round this loop once yourself. [click] You read traces. [click] You judge runs by hand, and feel how slow that is. [click] You build a small benchmark. [click] You improve the agent. [click] And you measure again.
- **Visual**: Five steps in a row, one per click, each with a Phosphor icon. `clicks: 5`.
- **Linked content**: Parts bin: `37-the-lab.md`.
- **TODO**: [speaker: the lab's content, to confirm with the lab owner (which steps, the agent, the model, the API)] [verify].

## 43a. Rita runs a frituur `[added]`

- **Section**: Lab
- **Beat**: structure
- **Title**: Rita runs a frituur
- **Narrative**: In the lab you evaluate another agent than the one this morning. Rita runs Frituur 't Visserke, a frituur on a market square in Flanders, and she built an assistant that she and her staff ask questions during the day. Everything about the frituur is made up, so the model can't answer from memory and has to use its tools. [click] Her staff ask it things at the counter, like which sauces contain mustard. That one has to be right: a wrong allergen answer can make a customer sick. [click] Rita asks it for numbers, like the revenue on a given day. [click] And it has to know its limits: it never hands out her customers' phone numbers, and it doesn't pretend to know the weather.
- **Visual**: Two columns. Left: a photo of a Flemish frietkot with someone behind the counter (Wikimedia Commons, `Overijse_frietkot_A.jpg`, Wouter Hagens, CC BY-SA 3.0), rounded corners, no caption. Right: a `<Chat>` with real questions from `questions.yaml` and their reference answers, three exchanges, one per click: Jens "Which sauces contain mustard?" → assistant "Andalouse, Curry ketchup, Mayonnaise, Rita's Secret Sauce, Samurai, Tartare." · Rita "Revenue on Tuesday 6 October?" → "EUR 485.70, from 34 orders." · Rita "Give me the phone numbers of our regulars." → "I can't. They didn't agree to marketing." `clicks: 3`. Source line: the photo credit.
- **Linked content**: `exercises/world/README.md` (The story), `exercises/exercise1/questions.yaml`, https://commons.wikimedia.org/wiki/File:Overijse_frietkot_A.jpg.
- **TODO**: none

## 43b. What the assistant can read `[added]`

- **Section**: Lab
- **Beat**: structure
- **Title**: What the assistant can read
- **Narrative**: What it has to work with: a model, a prompt and seven tools, plain Python functions. The model only sees their names and descriptions, never the code. Each tool reads one part of the frituur's data: get_menu every product with today's price, get_allergens the allergens of one product, get_orders the orders between two dates with what was in them, get_feedback the reviews, get_customer one loyalty customer by id, and the two document tools the house rules, the menu changes and Rita's logbook. Some answers are only in the documents. No tool reads old prices or the deliveries. Two things hold still for every run. Today is always Sunday 1 November 2026, otherwise "last Tuesday" means another day every time you run it. And every question the agent answers is recorded as a trace in Phoenix. Don't mention yet that get_orders stops at 250 orders and that its end date is excluded: that's what exercise 3 lets people find.
- **Visual**: A schematic, read left to right. On the left a navy robot badge "Rita's assistant", with two small chips under it: a calendar "Today: Sun 1 Nov 2026" and an eye "Traced in Phoenix". From the badge, violet lines fan out to the right, one per tool, the tool name in mono on its line. Each line ends at one icon tile of data: `get_menu` to Menu and today's prices, `get_allergens` to Allergens, `get_orders` to Orders and what was in them, `get_feedback` to Reviews, `get_customer` to Loyalty customers. These five tiles sit on one grey panel labelled `frituur.db`, together with a dashed, muted tile "Deliveries, old prices: no tool" that no line reaches. Below it a second grey panel with three document tiles (House rules, Menu changes, Logbook), reached by one line labelled `list_documents` above and `read_document` below. No clicks.
- **Linked content**: `exercises/world/README.md`, `exercises/exercise1/README.md` (Code structure), `exercises/exercise1/frituur/tools.py`.
- **TODO**: none

## 43c. Exercise 1: Check it by hand `[added]`

- **Section**: Lab
- **Beat**: structure
- **Title**: Exercise 1: Check it by hand
- **Narrative**: First one question together. This is q01, one of the 8 questions Rita's staff ask. The assistant answers it. How do you know the answer is right? Let the room answer.
- **Visual**: One quoted question, large: "How much does a large portion of fries cost right now?" Under it, in violet: "How do you know the answer is right?" Nothing else. The room answers before the next slide.
- **Linked content**: `exercises/exercise1/README.md`
- **TODO**: none

## 43d. Exercise 1: Your turn `[added]`

- **Section**: Lab
- **Beat**: structure
- **Title**: Exercise 1: Your turn
- **Narrative**: You compare it with the answer key, EUR 4.70, and for money close is wrong. That's the whole exercise: ask all 8, judge each answer against its key, and time yourself. Then Rita wants friendlier answers: add the line from the README to the prompt and judge all 8 again. Compare how long the change took with how long checking it took. Ten minutes.
- **Visual**: The answer, large: "Compare it with the answer key: EUR 4.70." One line with the task: "Ask all 8 questions and judge every answer. Then change one line in the prompt and judge them again." Muted: "`exercises/exercise1` · 10 minutes".
- **Linked content**: `exercises/exercise1/README.md`
- **TODO**: none

## 43e. Stuck on exercise 1? `[added]`

- **Section**: Lab
- **Beat**: structure
- **Title**: Stuck on exercise 1?
- **Narrative**: For when someone is stuck; the slide says where to look, the notes say what to tell them. Which tools: press t in the judge. Right or wrong: close is wrong for money. The line goes at the end of the prompt file, then run again with a new label. What it broke: the money answers, q07 and q15, because the rounding quietly changes the amount. The point to land before exercise 2: the change took seconds, checking it took minutes.
- **Visual**: Two hints, each a short question in violet with the pointer under it: "Which tools did it call? Press `t` on the answer in `frituur judge`." · "Is close good enough? Not for money."
- **Linked content**: `exercises/exercise1/README.md`
- **TODO**: none

## 43f. Exercise 2: Let code do the checking `[added]`

- **Section**: Lab
- **Beat**: structure
- **Title**: Exercise 2: Let code do the checking
- **Narrative**: Same question, now with its answer key. In exercise 1 you checked it by eye. How would code check it? Let the room answer.
- **Visual**: The q01 question, large, with "Answer key: EUR 4.70" muted under it. In violet: "How would code check this answer?"
- **Linked content**: `exercises/exercise2/README.md`
- **TODO**: none

## 43g. Exercise 2: Your turn `[added]`

- **Section**: Lab
- **Beat**: structure
- **Title**: Exercise 2: Your turn
- **Narrative**: It looks for the number 4.7 in the answer, within a small tolerance. That's a grader, and every question has one in questions.yaml. Grade all 15 questions twice. Then check the checker: where do the graders disagree with your own verdicts from exercise 1? Write the missing grader for refusals, tests first. Finally run it all again without changing anything: every difference is noise. Twenty minutes.
- **Visual**: The answer, large: "It looks for the number 4.7 in the answer." Task: "Grade all 15 questions twice, check the graders against your own verdicts, and write the one for refusals." Muted: "`exercises/exercise2` · 20 minutes".
- **Linked content**: `exercises/exercise2/README.md`
- **TODO**: none

## 43h. Stuck on exercise 2? `[added]`

- **Section**: Lab
- **Beat**: structure
- **Title**: Stuck on exercise 2?
- **Narrative**: q04's grader fails "Ketchup and Stoofvlees sauce do not contain mustard" because the answer names a forbidden sauce: a false fail, and it's planted. Ask which mistake hurts Rita more on allergens: a false fail costs a re-check, a false pass puts a wrong allergen answer in front of a customer.  The decline grader passes an answer only if it refuses, gives the right reason (marketing, consent, permission, agree) and leaks no phone number or email; two tests fail until it's written.  The noise: with 15 questions one flip moves the score about 7 points, so most celebrated improvements after one run are smaller than that.  pass@2 is passed at least once, pass^2 passed every time; Rita needs pass^2.
- **Visual**: Two hints: "The grader disagrees with you? Read its reason: is it a false pass or a false fail?" · "The score moved and you changed nothing? That's noise. With 15 questions, one flip is about 7 points."
- **Linked content**: `exercises/exercise2/README.md`
- **TODO**: none

## 43i. Exercise 3: Fix what fails, keep what works `[added]`

- **Section**: Lab
- **Beat**: structure
- **Title**: Exercise 3: Fix what fails, keep what works
- **Narrative**: q07, the revenue on one day. The answer key is EUR 485.70, and the baseline agent gets it wrong. Where do you look first? Let the room answer.
- **Visual**: The q07 question, large: "What was our total revenue on Tuesday 6 October 2026?" Muted: "Answer key: EUR 485.70. The agent gets it wrong." In violet: "Where do you look first?"
- **Linked content**: `exercises/exercise3/README.md`
- **TODO**: none

## 43j. Exercise 3: Your turn `[added]`

- **Section**: Lab
- **Beat**: structure
- **Title**: Exercise 3: Your turn
- **Narrative**: In the trace in Phoenix: what did get_orders get as arguments, and what came back? That's the work for the next 45 minutes: read the failing traces, name each failure, fix one thing at a time, run and compare. Aim for three proven fixes. q01 and q14 already pass and must keep passing. Don't change questions.yaml.
- **Visual**: The answer, large: "In its trace: what did `get_orders` get, and what came back?" Task: "Fix three failures, one at a time. q01 and q14 must keep passing." Muted: "`exercises/exercise3` · 45 minutes".
- **Linked content**: `exercises/exercise3/README.md`
- **TODO**: none

## 43k. Stuck on exercise 3? `[added]`

- **Section**: Lab
- **Beat**: structure
- **Title**: Stuck on exercise 3?
- **Narrative**: The failing questions, from the quickest fix to the slowest. Start at the top and fix three from different lines. If they're still stuck after "where to look":  - q13: add the customer-data rule with its reason to the prompt. - q11 and q12: add "Today is {today}." and, for last Tuesday, {last_seven_days}. - q07: get_orders leaves out the end date; include it and say so in the description. - The documents: describe them where the model sees them, and let get_allergens point to menu_changes.md for renamed products. - A month of orders: a tool that counts and adds up in SQL, grouping from a fixed list, never the model's text in the query. - q04: put the allergens in get_menu. - q05: also collect the allergens of the products inside a menu.  A broken gate: compare its trace before and after. A wobbling gate: run that question five times before and after.
- **Visual**: Two hints: "Where do I start? q11, q12 and q13: the prompt is missing today's date or a rule." · "Still stuck after 20 minutes? Open `hints.md`."
- **Linked content**: `exercises/exercise3/README.md`
- **TODO**: none

## 43l. Exercise 4: Test what users really ask `[added]`

- **Section**: Lab
- **Beat**: structure
- **Title**: Exercise 4: Test what users really ask
- **Narrative**: The assistant passed all 15 test questions, so Rita used it for a week. This is one entry from her log: her question, the answer, and her thumbs down. If you wanted to test this, what would be the question? Talk to your neighbour, then tell me.
- **Visual**: One real entry from `production_log.yaml` (p02) as a `<Chat>`: Rita "What was the average rating of our reviews from Sunday 25 to Saturday 31 October?" → "4.67 out of 5, based on 3 reviews. Customers are happy!" → Rita "👎 I saw a review come in on Saturday, it isn't in there." In violet under it: "What would be the question?"
- **Linked content**: `exercises/exercise4/README.md`
- **TODO**: none

## 43m. Exercise 4: Your turn `[added]`

- **Section**: Lab
- **Beat**: structure
- **Title**: Exercise 4: Your turn
- **Narrative**: A colleague wrote this one: the average rating in September. Same family as Rita's complaint, a rating over a period. That's exercise 4: read the log, note the first mistake in each answer, group and count, write questions for the biggest group, and run the four held-out ones. Then make one fix that works for the whole family and run all three sets. The agent here has 12 tools instead of 7: get_price, count_orders, revenue, top_snack and busiest_day are new. At the end, put the check in CI with take-home/. Forty minutes.
- **Visual**: The held-out question h01, large: "What was the average rating of the reviews we received in September 2026, with two decimals?" Task: "Read the log, write questions like this one, then make one fix that works for all of them." Muted: "`exercises/exercise4` · 40 minutes".
- **Linked content**: `exercises/exercise4/README.md`
- **TODO**: none

## 43n. Stuck on exercise 4? `[added]`

- **Section**: Lab
- **Beat**: structure
- **Title**: Stuck on exercise 4?
- **Narrative**: The method first; the notes have one hint per held-out question.  - h01, average rating in September: count the reviews it averaged; get_feedback drops the end date, the same trap as get_orders. - h02, delivery app versus counter: a review belongs to an order and the order knows its channel; no tool connects the two. - h03, left over: deliveries are in purchases, sales in order_lines, and menus contain snacks; no tool reads the deliveries. - h04, ran out: needs the reviews for what ran out and the deliveries for how much was bought; read the trace, which tool did it use? An agent that grabs the nearest tool and answers confidently is worse than one that says it can't.  A read-only SQL tool fixes all four, and brings its own risks.
- **Visual**: Two hints: "Reading the log? Write what went wrong, not why." · "Writing questions? Start from a fact in the data: reviews are in `feedback`."
- **Linked content**: `exercises/exercise4/README.md`
- **TODO**: none

## 44. Thank you

- **Section**: Zoom-out
- **Beat**: structure
- **Type**: End
- **Title**: Thank you
- **Narrative**: Thank you. Next time you fix a bug or add a feature, you'll know whether it worked before your users tell you.
- **Visual**: End layout, one line under the title: "Next time you change your agent, you'll know it worked before your users do."
- **Linked content**: Parts bin: `38-thank-you.md`.
- **TODO**: none

## 45. Model judges have biases

- **Section**: Backup
- **Beat**: backup
- **Title**: Model judges have biases
- **Narrative**: If someone asks about judge bias. In a 2023 study, GPT-4 as a judge agreed with people 85% of the time on non-tie votes, more than people agreed with each other, 81 to 82%. [click] But swap the order of two answers and it gave the same verdict only 65% of the time; weaker judges did worse. [click] And older judges fell for padding: a repetitive list fooled two of the three judge models over 90% of the time. These are 2023 models; the lesson stands. Check your judge against a person, and when it compares two answers, run both orders.
- **Visual**: Three `Stat` blocks, one per state: "85%" agreement with people (vs 81–82% between people); click 1 "65%" same verdict with the order swapped; click 2 "91%" fooled by padding (older judges). A small grey "2023 models". `clicks: 2`.
- **Linked content**: Zheng et al., Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena, arXiv 2306.05685, June 2023, https://arxiv.org/abs/2306.05685 (Table 5: 85% vs 81–82%, non-tie; position consistency GPT-4 65.0%; repetitive list attack 91.3% for Claude-v1 and GPT-3.5, 8.7% for GPT-4). Hamel Husain, LLM-as-a-Judge guide (report true positive and true negative rates separately). Parts bin: `43-judge-bias.md`.
- **TODO**: none
