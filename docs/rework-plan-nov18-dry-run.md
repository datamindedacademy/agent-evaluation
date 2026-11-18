# Agent evaluation: concept plan (after the Nov 18 dry run)

The concept plan in the `course-build` format: the future outline header plus the story, one line per beat. It was agreed with the speaker by hand, so the skill's three proposers are skipped; the whole-talk read runs on this file. The brainstorm version it replaces is in git (`d5ba8bf`). Approved by the speaker on Nov 18, with the whole-talk read's changes folded in (`.rework/story/r1.md`).

**Trigger, in short.** The Nov 18 dry run liked the content (the loop, Swiss cheese, the grader ladder as unit versus integration tests, hill and gate, pass@k versus pass^k, abstract first then grounded, the learnings from our work). It broke on the structure: the order jumped, too many threads (loop, system picture, freeze boxes, cheese, five tags) so nothing was a thread, everything sat under "Does it work?", repetition, too abstract with no example to hold on to, "only an expert can tell" blurred with "you don't know the tasks", the grader never explained as a concept, freezing didn't say what you vary and what you hold still, filler (the 1936 poll), vocabulary too late.

**Starting point.** Start fresh on the story; the dry-run deck (`d5ba8bf`) is the parts bin. Kept as they are: the theme, `patterns.md`, the components, `source-material/`.

## Promise and point of view

**Promise.** After this module a participant can set up a first evaluation of their own agent: record its runs as traces, write references for ten real tasks, pick a grader per checkpoint, read a score as pass@k or pass^k, freeze what can move, and turn every failure a user finds into a test.

**Point of view.** We believe an agent is measured like an experiment: one run is one sample, read the steps not only the answer, check the outcome first with the cheapest grader that works, start small from real failures, and you are not your user. We advise against trusting a leaderboard for your own tasks, judging an agent on a demo run, a model judge for what code can check, and waiting for a perfect benchmark before shipping.

## Time slot and audience

About 90 minutes of theory for data engineers (intermediate; they have done the earlier agentic AI modules and have been on call), then the hands-on lab in a separate deck. No break slide: the speaker places the break live. About two minutes per slide.

## Deck choices

| Choice | This deck |
|---|---|
| Threads | Changed: the loop appears only at the start (the question) and at the end (the answer). The on-call agent is the running example. No other picture or tag comes back as a callback. |
| Goal and remember | Changed: no goal or remember slide per section. Step 0 states the goal and the trade-off once; each step's principle is its remember; the zoom-out is the remember of the whole talk. |
| Example | Changed: the on-call agent is illustrative, not something the team built. Real learnings (the knowledge agent, the coding benchmark of small local models) appear as one-line "Learning from our work" moments, with the pill, only where they prove a point. |
| Step shape | Changed: four beats per step, Problem (one moment on the on-call agent) → Principle (abstract, the term in bold and defined) → How (on the on-call agent) → Learning from our work (only when a real one exists). Test: all four fit in one line each. |
| Titles | Default. |
| Callbacks | Only the loop, at step 0 and Z4. |

## Threads

1. **The loop**: drawn once in step 0 as the question (does it work? why? fix it, better or worse?), closed in Z4 as the answer with the steps mapped onto its stations. Never in between.
2. **The on-call agent for a data platform**: it searches runbooks and the data catalog (RAG), runs SQL or Python against the warehouse, and calls the orchestrator API (job status, rerun a job, open a ticket). We are the engineers of all of it. Anchor task: "Why is the sales dashboard empty this morning?" It searches and finds the "late load" page; runs SQL (yesterday's partition has 0 rows); calls the orchestrator (the ingest job failed) and reruns it; answers "The load failed at 02:10, I reran it, data is back." It is a lab specimen, never a plot: one moment per step.

## Hero slides

- Step 0: the loop as the question.
- Step 3: the anchor task as a span tree, one early slip driving the rest.
- Step 5: the grader as two choices, what you look at × who looks, on four checkpoints of one trace.
- Step 7: pass@k versus pass^k on the rerun.
- Step 11: hill and gate.
- Z2: Swiss cheese with three slices.
- Z4: the loop again, now answered.

## Opening (first five minutes)

The audience knows how to change a pipeline with tests in CI. Step 0: you change an agent (a fix, a new tool) and you don't know if it worked; with a pipeline you'd run the tests, with an agent what are the tests? The loop is drawn once as that question. The trade-off: measuring costs time and experts; not measuring costs users. Step 1 puts the on-call agent on the table so every later idea has something to land on.

## Sections

Budget: about 41 slides. The grouping into sections is for the workflow (one writer each); on the slides the unit is the step.

### A. The question and the agent (steps 0–1), 5 slides, about 8 min

Question: how do you know a change to an agent worked?
- **0.** Problem: you change an agent and don't know if it worked. Principle: **evaluation** means knowing before your users do; measuring costs time, not measuring costs users. How: abstract, the loop drawn once as the question. Includes the cover.
- **1.** Problem: too abstract without something to look at. Principle: an agent is more than a model: a model with instructions and tools gets an **input**, acts on an **environment** and leaves an **outcome**. How: the on-call agent, its three capabilities and the anchor task.

### B. One run (steps 2–4), 9 slides, about 18 min

Question: what do you need to judge one run?
- **2.** Problem: asked twice, two different answers, one reran the job and one didn't. Principle: one run is one sample (**trial**). How: two runs of the anchor task. (Felt here: same input, different output.)
- **3.** Problem: the answer is wrong, but where? Principle: record every run, read the steps not only the answer; errors compound, one early slip drives the rest (**trace, span**). How: the anchor task as a span tree drawn by hand (wrong runbook page → wrong diagnosis → wrong job rerun), then the same run in Phoenix as the tool of the lab; no tour. (Felt here: errors compound.)
- **4.** Problem: is the answer right? You can't tell; the data owner can. Principle: compare against a **reference** written by someone who knows: the must-haves, clear enough that two experts give the same pass or fail; what's beyond them varies by user, and that's fine. An input plus its reference is a **task**. How: the reference for the anchor task, from the ticket the data owner closed the last time the dashboard went empty: cause, action taken, current state; the job id or the affected tables are extras that depend on who asks. Said explicitly: an expert can name a task in a minute but needs hours to write its reference. (Felt here: only an expert can tell.)

### C. Grading (steps 5–7), 8 slides, about 16 min

Question: how do you check many runs without doing it by hand?
- **5.** Problem: checking by hand doesn't scale, and four different things came out. Principle: a **grader** is two choices, what you look at (the outcome, the answer, or a step on the way; outcome first) × who looks (**code, model, person**; cheapest first; the model is only named here, step 6 explains it). Testing one span alone is the unit test; the whole task is the integration test. How: four checkpoints on one trace: right page (top 3), same rows as a trusted query, job rerun once (check the orchestrator, not the words), the explanation. One forward line: "and no, the test doesn't rerun your production jobs; step 9 says where it runs".
  - Generated questions, one slide with four clicks: (1) a reference needs a question and its right answer, and users give you questions without answers; (2) flip it: take one chunk (one runbook page) and have a model write the question it answers, with real user questions setting the style; (3) every question now knows its right chunk, so code scores the search tool alone: is the chunk in the top results, at what rank; (4) the limit: one right chunk per question, while real questions often need several, so it tests the tool, not the agent.
- **6.** Problem: code can't judge the explanation. Principle: a **model judge**: pass or fail, one thing per judge, checked against human grades. How: judging "The load failed at 02:10…". Judge bias goes to a backup slide.
- **7.** Problem: 3 out of 4 passed: good or bad? Principle: it depends on the stakes: average, **pass@k**, **pass^k**. How: a right diagnosis 3 in 4 is fine; rerunning the job twice in 1 of 4 is not.

### D. Many tasks, a moving world (steps 8–9), 5 slides, about 10 min

Question: what does one score across many tasks mean, and when can you trust it?
- **8.** Problem: one task says nothing about the rest. Principle: a **test set** is real tasks; running the agent on it and grading each run is a **benchmark**. How: start with ten past incidents with known fixes. Learning (first use, one spoken line: we benchmarked small local models on coding tasks): on the coding benchmark, models tied on public leaderboards differed on our own tasks, so a leaderboard gives a shortlist and your tasks give the answer.
- **9.** Problem: the score moved and you changed nothing. Principle: freeze what you can, repeat the rest, record everything; say what you vary (instructions, tools, skills, model) and what you hold still (model version, test set, data snapshot, API version) (**snapshot, pinning**). How: a new partition landed; the orchestrator API changed. So the benchmark runs the on-call agent against a frozen copy: a data snapshot, a pinned orchestrator API, recorded tool responses or a test orchestrator, never production jobs `[speaker: what the team really freezes]` `[verify]`. Learning (first use, one spoken line: we built a knowledge agent that answers questions from an organisation's documents and papers): we fixed the knowledge agent while its sources kept changing, so a better answer could come from either; only a frozen snapshot told them apart. (Felt here: everything moves.)

### E. Improve it (steps 10–12), 8 slides, about 16 min

Question: it fails; how do you fix it without breaking something else?
- **10.** Problem: it fails, but which fix? Principle: **error analysis**: read many traces, note the first mistake, count; the trace points to the kind of fix (tools, context, data, model). How: the wrong runbook page found → a better description for the search tool. Phoenix returns once, for reading many traces. Learning: the knowledge agent missed the 2023 paper; the trace showed every chunk came from one 2024 paper, so the fix was in the search tool, not the model.
- **11.** Problem: fixed it, but did you break something? Principle: better where you aimed, nothing else broke; passing tasks graduate from the **hill** (capability tasks) into the **gate** (regression tasks). How: the new task climbs; the old incidents still pass. Learning: the questions users were happy with became the gate; after the fix, all 41 still passed.
- **12.** Problem: tests green, and a user still finds a bug. Principle: you are not your user; new tasks come from users (**beta testers, production traces**). How: an analyst asks "backfill only the EU partitions". Learning: users asked who works on a project in a department, and it failed because the HR data wasn't in the system; no test had that task. (Felt here: you don't know the tasks.)

### F. Zoom-out (Z1–Z4) and the lab, 6 slides, about 12 min

Question: that was a lot of pieces; why so many, and how do they fit over the life of an agent? Each part answers the one before.
- **Z1.** Agents are hard to measure, for five reasons, named together, one line each, in the same words the steps' problem lines used, pointing back to where they were felt: only an expert can tell (4), you don't know the tasks (12), same input, different output (2, 7), everything moves (9), errors compound (3). No re-explaining.
- **Z2.** No single check handles all five, so stack them like Swiss cheese. The benchmark handles same input different output, everything moves (frozen) and errors compound (traces); their hole: only the tasks you thought of. Beta testers handle only an expert can tell and you don't know the tasks, with depth per person (what's missing, why, the product as a whole); their hole: a sample, few people, slow, not every change. Production handles you don't know the tasks at full scale, the whole population of users; its hole: users find it first. Closes the trade-off from step 0: how many slices you need depends on what the agent can break; one that only reads runbooks needs fewer than one that reruns jobs.
- **Z3.** It's never finished: the test set grows with your users. The task map: the on-call agent's clusters fill in over time (ten incidents, then a hidden cluster from beta users, then production). Ten tests today beat a perfect benchmark that never ships.
- **Z4.** Put together, that's the loop, and it answers the opening question: the loop from step 0 with the steps on its stations (does it work? 2–8 · why? 3, 10 · fix it 10 · better or worse? 9, 11). A new feature, model or kind of question goes round again. Ends on the loop alone.
- **Lab bridge**: one slide on what the lab does (read the traces, judge by hand and feel how slow it is, build a benchmark, improve the agent, measure again). Details to confirm with the lab owner.
- The end slide.

## Decided

1. Build-up, not the loop as table of contents: each concept arrives when its absence hurts.
2. One example agent, the on-call agent for a data platform, with the anchor task above.
3. No section on the knowledge agent: our learnings appear inside the steps only.
4. Four beats per step; the abstract principle is never skipped; principles and terms are always there.
5. Step principles live in their step only. Big-picture principles (the five reasons, Swiss cheese, the loop, tasks over time, start small) are named first in the zoom-out.
6. The grader is two choices (what you look at × who looks); graders per capability come from one trace with several checkpoints, not a catalogue by agent type.
7. The first test set is the incident history: past tickets are tasks with known fixes.
8. No steps merged; traces come as early as possible (step 3).
9. Phoenix at step 3 after the hand-drawn trace, once more at step 10. No tour.
10. Errors compound bites at step 3; step 10 uses it only as the reason to note the first mistake.
11. Fix gets a simple example: a better description for the runbook search tool.
12. The task map lives in Z3 only. Step 8 says "start with ten past incidents".
13. Production's slice is the whole population of users, not "everything moves" (that stays with automated tests on a frozen setup).
14. The step 0 trade-off closes in Z2; Z4 ends on the loop alone.
15. Disagreement between experts beyond the must-haves is not a defect but different user profiles; said once at step 4, no reconciliation techniques; personalisation per profile is out of scope.
16. Beta testers' value is depth per person.
17. "Learning from our work" moments are real learnings only, one line each, phrased as the lesson; a number or name appears only if it carries the point.
18. Each concept is said once, in its step or in the zoom-out; every repeat is a defect.
19. Terms: **reference** is the one word for what counts as right for an input (never "answer key" or "golden"; step 4 says once that tools also call it a golden, an expected output or a reference solution). A task is an input plus its reference; a trial is one run of a task; a test set is a set of tasks; running the agent on a test set and grading each run is a benchmark. Hill = capability tasks, gate = regression tasks. "Outcome" is the one word for the state the agent leaves (never "final state").
20. Each step's problem line says its reason in the exact words Z1 will use, without calling it a reason, so Z1's pointers land without tags.
21. Each source of learnings gets one spoken line at its first use: the coding benchmark at step 8, the knowledge agent at step 9.
22. Judge bias is a backup slide. The coding benchmark's hidden-tests learning and the harness-bug learning are cut.

## Names, numbers, sources

- No client or organisation name anywhere: our system is "the knowledge agent we built". The source deck `source-material/ai-roadshow-2026-kbc.md` names the client and mixes real events with illustrations (its "two users, opposite verdicts" slide was not real), so every item taken from it is checked with the speaker.
- Allowed names: Phoenix (open source), Python, SQL. Others only where the speaker adds them.
- Real numbers that may appear: the 41 questions in the gate. Anything else gets `[verify]`.
- Sources: `source-material/` (roadshow extraction, `small-llms-agentic-coding.md`, `demystifying-evals.md`, `gap-research.md`).

## Colours and shared pieces

- Colours: the `rules.md` defaults (violet look here now, navy the system, grey context or done, coral danger only).
- Reused from the parts bin: `EvalLoop` (step 0, Z4), `DmCheese` (Z2), `DmTaskMap` (Z3), `DmEvidence` (learning moments), the generic slides for pass@k, hill and gate, and the grader from `d5ba8bf`.
- Not reused: `DmHard` (the five reason tags), `DmSystem` callbacks, `DmAgents`.

## Cut

- The knowledge agent section, and the knowledge agent as the running example.
- The tag system for the five reasons, and every callback of the system picture, the cheese and the task map.
- The four separate "when it searches / answers / acts / runs code" blocks: the capabilities are now checkpoints on one trace.
- The 1936 poll.
- Repeated summaries and per-station remember screens.
- Details that carry no lesson ("80 papers re-chunked", data snapshots being harder than code versions).

## Open questions

1. The real Phoenix screenshot for steps 3 and 10: later.
2. Is about 41 slides for 13 steps plus the zoom-out right for about 90 minutes? Section A–F budgets above are a first guess.
3. The lab bridge: confirm the lab's content with its owner (the old header describes a bare-bones Python agent on a small model against a fixed task set; the brainstorm said an agent talking to a poorly designed API).
4. Step 9: what the team really freezes, for the on-call agent's How.
