# Agent evaluation: rework plan (Nov 18 dry run)

A plan at the concept level, not a slide map. It decides the story, the example, the steps and what each step must teach. Slides come only after this plan is agreed. It replaces `docs/rework-plan-nov18.md` (the morning plan), which led to the version shown at the dry run.

Status: work in progress, brainstorm with the speaker. Decided items are marked **Decided**, open ones are listed at the end.

## What the dry run said

**What worked**
- The content: clearer and less confusing than the Nov 17 version ("The content was very good").
- The loop as the idea behind evaluation; Swiss cheese; the grader ladder seen as unit versus integration tests; hill and gate with tasks graduating into the regression set; pass@k versus pass^k.
- Abstract first, grounded after.
- The learnings from our own work: testing the tools on their own, user testing, user feedback → trace → fix → back into the tests.

**What broke**
- **The structure.** The audience got lost when the order jumped; the speaker couldn't tell the story from the slides.
- **Too many threads.** The loop, the system picture, the freeze boxes, the cheese and the five reason tags all came back again and again. "If you have too much stuff that is supposed to be a thread, then nothing is a thread." The loop itself got lost.
- **Everything ended up under "Does it work?".** The loop has four stations but only two ideas (measure, diagnose), so it can't work as the table of contents.
- **Repetition** again.
- **Too abstract, no example to hold on to.** Stefan asked whether it was all specific to Atlas.
- **"Only an expert can tell" and "you don't know the tasks" blurred.**
- **The grader was never explained as a concept**: only the model judge got time, and not the idea that an LLM output is graded on several things (content, style, faithfulness, length) where code gets one binary test.
- **Freezing didn't say what you vary** and what you hold still, and didn't show that a change in the data moves the score.
- **What counts as right depends on what the agent does**, and there was no way to show that without a different agent per case.
- **Filler** (the 1936 poll) and **vocabulary too late**.

## Decisions so far

1. **Decided: build-up, not the loop as table of contents.** The loop opens the talk as the question (drawn once, abstract) and closes it as the answer (the zoom-out). In between, each concept arrives at the moment its absence hurts. The loop is not a running thread.
2. **Decided: one example agent, the on-call agent for a data platform.** It searches runbooks and the data catalog (RAG), runs SQL or Python against the warehouse (scripts), and calls the orchestrator's API (job status, rerun a job, open a ticket). We are the engineers of all of it. Its anchor task: "Why is the sales dashboard empty this morning?"
3. **Decided: no Atlas section.** Learnings from Atlas and from the coding benchmark of small local models appear inside the steps, as short "from our work" moments, only where they prove a point.
4. **Decided: every step follows the same four beats.** Problem (one moment on the on-call agent) → Principle (abstract, why it happens for any agent and what to do, with the term in bold and defined) → How (what it looks like on the on-call agent) → From our work (only when there's a real one). The test for every step: all four fit in one line each. The agent is a lab specimen, never a plot: one moment per step.
5. **Decided: principles and terminology are always there.** The abstract beat is never skipped; it's the speaker's voice.
6. **Decided: two kinds of principle.** Step principles are local and live in their step only. Big-picture principles (why agents are hard to measure, Swiss cheese, the loop, tasks over time, start small) are named for the first time in the zoom-out, once the audience has felt the pieces.
7. **Decided: the grader is two choices.** What you look at (final state, answer, or a step on the way; outcome first) × who looks (code, model, person; cheapest first). Graders per capability come from one trace with several checkpoints, not from a catalogue by agent type. Testing one span alone is the unit test; the whole task is the integration test.
8. **Decided: the first test set is the incident history.** Past tickets are tasks with known fixes.
9. **Decided: no steps merged for now.** Traces come as early as possible (step 3).
10. **Decided: Phoenix at step 3**, after the idea: first the trace drawn by hand, then the same run in Phoenix as the tool they'll use in the lab. No tour. It comes back once at step 10 for reading many traces. The screenshot is a later concern.
11. **Decided: "errors compound" bites at step 3**, in the trace (wrong runbook page → wrong diagnosis → wrong job rerun). Step 10 uses it only as the reason to note the *first* mistake.
12. **Decided: Fix gets a simple example**: a better description for the runbook search tool.
13. **Decided: the task map lives in Z3 only.** Step 8 says "a test set is real tasks, start with ten past incidents"; Z3 shows that it's a sample and fills in over time.
14. **Decided: production's slice is the whole population of users.** Its contribution is seeing what all users actually ask and hit, not handling "everything moves": that stays with automated tests on a frozen setup (pinned production traces let you replay a bad day and see why, but that's reading, not freezing).
15. **Decided: the trade-off from step 0 closes in Z2**, as "how many slices you need depends on what the agent can break". Z4 ends on the loop alone.
16. **Decided: disagreement between experts is not a defect.** The reference holds the must-haves, the parts every expert expects; two experts must give the same pass or fail on those. Beyond them, different people want different things (an engineer wants the job id and the error, an analyst wants which tables are affected), and that's a sign of different user profiles, not of a wrong answer. Said once at step 4, no reconciliation techniques. Personalising the output per profile (for example with memory) is out of scope: too advanced for this course.
17. **Decided: beta testers' value is depth per person.** They say not only whether an answer is right but what's missing, and you can sit with them and think about the product as a whole. They are a sample, but each one gives you far more than a production user does.
18. **Decided: "from our work" moments are learnings, and only real ones.** Each is one line, phrased as the lesson; a number or a name appears only if it carries the point (no "80 papers re-chunked"). The KBC roadshow deck mixes real events with illustrations (the "two users, opposite verdicts" slide was not real), so each moment taken from it is checked with the speaker.

## The example agent

**The on-call agent for a data platform.** An engineer or analyst asks it about a broken or suspicious dataset; it searches, checks and, when needed, acts.

Its anchor task, used across the steps:

> "Why is the sales dashboard empty this morning?"
> 1. **Searches** the runbooks and finds the "late load" page.
> 2. **Runs** SQL: yesterday's partition has 0 rows.
> 3. **Calls** the orchestrator API: the ingest job failed, and reruns it.
> 4. **Answers**: "The load failed at 02:10, I reran it, data is back."

Why this agent: each capability needs a different kind of reference (the right page, the same rows as a trusted query, the right end state, the right words); pass^k is obvious (rerunning a backfill twice in four tries is not "75% good"); errors compound visibly; the environment moves on its own (nightly data, API versions); and the audience has been on call.

## The steps

| # | Problem (on the agent) | Principle | Terms | How (on the agent) | Learning from our work |
|---|---|---|---|---|---|
| 0 | You change an agent and don't know if it worked | Know before your users do. Measuring costs time; not measuring costs users | evaluation | Abstract; the loop drawn once as the question | |
| 1 | Too abstract without something to look at | An agent is more than a model: model, instructions, tools, environment, outcome | input, environment, outcome | The on-call agent and its three capabilities | |
| 2 | Asked twice, two different answers: one reran the job, one didn't | One run is one sample | task, trial | Two runs of the anchor task | |
| 3 | The answer is wrong, but where? | Record every run; read the steps, not only the answer. Errors compound: one early slip drives the rest | trace, span | The anchor task as a span tree, drawn by hand, then in Phoenix | |
| 4 | Is the answer right? You can't tell; the data owner can | Compare against a reference written by someone who knows: the must-haves, clear enough that two experts give the same pass or fail. What's beyond them varies by user, and that's fine | reference | The resolution of last month's incident: cause, action taken, current state. The job id or the affected tables are extras that depend on who asks | |
| 5 | Checking by hand doesn't scale, and four different things came out | A grader: what you look at × who looks. Outcome first, cheapest grader first | grader; code, model, person | Four checkpoints on one trace: right page (top 3), same rows, job rerun once (check the orchestrator, not the words), the explanation | Atlas: real questions rarely come with answers, so start from the answer: generate questions from chunks, and each one knows its right chunk (see below). Coding benchmark: hidden tests are the grader |
| 6 | Code can't judge the explanation | A model as judge: pass or fail, one thing per judge, checked against human grades | model judge | Judging "The load failed at 02:10…" | Judge bias, if time |
| 7 | 3 out of 4 passed: good or bad? | It depends on the stakes: average, pass@k, pass^k | pass@k, pass^k | Diagnosis right 3 in 4 is fine; rerunning the job twice in 1 of 4 is not | |
| 8 | One task says nothing about the rest | A test set is real tasks; start small, from real failures | test set, benchmark | Ten past incidents with known fixes | Coding benchmark: models tied on public leaderboards differed on our own tasks, so a leaderboard gives a shortlist, your tasks give the answer |
| 9 | The score moved and you changed nothing | Freeze what you can, repeat the rest, record everything. Say what you vary (instructions, tools, skills, model) and what you hold still (model version, test set, data snapshot, API version) | snapshot, pinning | A new partition landed; the orchestrator API changed | Atlas: we fixed the agent while the sources kept changing, so a better answer could come from either; only a frozen snapshot told them apart. Coding benchmark: a bug in our harness, not the model, moved the score |
| 10 | It fails, but which fix? | Read many traces, note the first mistake, count; the trace points to the kind of fix (tools, context, data, model) | error analysis | Wrong runbook page found → a better tool description | Atlas: the answer missed the 2023 paper; the trace showed every chunk came from one 2024 paper, so the fix was in the search tool, not the model |
| 11 | Fixed it, but did you break something? | Better where you aimed, nothing else broke; passing tasks graduate into the gate | hill (capability tasks), gate (regression tasks) | The new task climbs; old incidents still pass | Atlas: the questions users were happy with became the gate; after the fix, all 41 still passed |
| 12 | Tests green, and a user still finds a bug | You are not your user; new tasks come from users, over time | beta testers, production traces | An analyst asks "backfill only the EU partitions" | Atlas: users asked who works on a project in a department, and it failed because the HR data wasn't in the system; no test had that task. Beta testers wrote down what was missing, not only right or wrong |

**Step 5, how the generated questions work.** The dry run didn't explain this, so it gets its own beat:
1. The problem: a reference needs a question *and* its right answer, and users give you questions without answers.
2. Flip it: start from the answer. Take one chunk (on the on-call agent, one runbook page) and have a model write a question that chunk answers. Real user questions set the style and scope, so the generated ones sound like users.
3. Now every question knows its right chunk, so a code grader can score the search tool alone: is the chunk in the top results, and at what rank.
4. The limit: a generated question has exactly one right chunk, while real questions often need several. It tests the tool, not the whole agent.

## Where the five reasons bite

The zoom-out names them; the build-up has to make each one felt first.

| Reason | Where it bites |
|---|---|
| Only an expert can tell | Step 4: only the data owner knows if the answer is right |
| You don't know the tasks | Step 12: the analyst asks something nobody wrote down |
| Same input, different output | Step 2, paid off in step 7 |
| Everything moves | Step 9 |
| Errors compound | Step 3 |

The difference between the first two, said explicitly: an expert can name a task in a minute but needs hours to write the right answer; you can have one without the other.

## The zoom-out (draft, under discussion)

It answers the question the audience now has: "That was a lot of pieces. Why so many, and how do they fit together over the life of an agent?" Each part answers the one before. About 10 minutes, then the lab.

- **Z1. Why so many pieces: agents are hard to measure, for five reasons.** Named together for the first time, one line each, pointing back to the step where they were felt. No re-explaining.
- **Z2. No single check handles all five, so stack them like Swiss cheese.** Automated tests, beta testers, production; which reasons each handles and where its holes are.

  | Slice | Handles | Its holes |
  |---|---|---|
  | Automated tests | Same input, different output; everything moves (frozen); errors compound (traces) | Only checks the tasks you thought of |
  | Beta testers | Only an expert can tell; you don't know the tasks. Depth per person: what's missing, why, and the product as a whole | A sample: few people, slow, not every change |
  | Production | You don't know the tasks, at full scale: the whole population of users, not a sample | Users find it first |

  It closes the trade-off from step 0: how many slices you need depends on what the agent can break. An on-call agent that only reads runbooks needs fewer than one that reruns jobs.

- **Z3. It's never finished: the test set grows with your users.** The task map lives here: the on-call agent's clusters fill in over time (ten incidents, then a hidden cluster from beta users, then production). Every hole becomes a test, on the hill first, then in the gate. Ten tests today beat a perfect benchmark that never ships.
- **Z4. Put together, that's the loop, and it answers the opening question.** The loop from step 0, with the steps mapped onto its stations (does it work? 2–8 · why? 3, 10 · fix 10 · better or worse? 9, 11). A new feature, a new model or a new kind of question goes round again.
- **Then the lab**: an agent that talks to a poorly designed API. Read the traces, judge by hand and feel how slow that is, build a benchmark, improve the agent, measure again. Details to confirm with the lab owner.

## Rules for the rework

- **One thread: the loop**, and only at the start and the end. No other picture or tag comes back as a callback.
- **Each concept is said once**, in its step or in the zoom-out. Every repeat is a defect.
- **Four beats per step**, abstract principle always present.
- **The example never has a plot of its own**: one moment per step.
- **"From our work" moments are short**: one line or one picture, as proof.
- **Plain titles, less text**: part of why the content felt clearer this time.
- **Budget**: about 90 minutes of theory.

## What goes

- The Atlas section, and Atlas as the running example.
- The tag system for the five reasons, and every callback of the system picture, the cheese and the task map.
- The four separate "when it searches / answers / acts / runs code" blocks: the capabilities are now checkpoints on one trace.
- The 1936 poll.
- Repeated summaries and per-station remember screens.

## Open questions

1. The real Phoenix screenshot for steps 3 and 10: later.
2. Is 13 steps plus the zoom-out the right size for about 90 minutes? Revisit once the steps are agreed.

## Next

1. Agree the open questions above.
2. Rewrite the header of `outline.md` and `docs/rework-story.md` from this plan: story, example agent, steps, the concept list with each concept's home.
3. Only then map steps to slides and run `course-rework`, with this plan and the transcript as inputs.
