# Agent evaluation: rework plan (Nov 18 feedback)

A plan only; nothing in `pages/`, `outline.md` or `slides.md` has changed yet. Slide numbers refer to the current deck.

## The change in one line

Part 1 stops being a list of concepts and becomes **the loop itself, told for any agent**: Does it work? → Why? → Fix → Better or worse?. Part 2 then takes the knowledge agent once round the same loop. "Does it work?" grows: first the principles (goldens, test set as a sample, graders, counting), then how goldens and graders look for each kind of task.

## New structure (about 37 main-line slides)

### Intro (3)

| # | Slide | From | Change |
|---|---|---|---|
| 1 | Agent evaluation | 01 | none |
| 2 | Fix it, or add a feature, with confidence | 02 | Last click hands over to the loop, not to the knowledge agent |
| 3 | Every change goes round one loop | 05 | Agnostic: no knowledge agent, no 6,000 users. It becomes the map; later slides carry the station as their tag |

### Before the loop: what measuring needs (5)

| # | Slide | From | Change |
|---|---|---|---|
| 4 | You can't improve what you can't measure | 06 | Last line now leads to "first, what are we measuring?" |
| 5 | An agent is more than a model | 08 | **Moved before the five reasons**, so people have the picture first. The five words stay; add that a task is an input plus its golden |
| 6 | Five reasons an agent is hard to measure | 07 | Moved after 5; each reason points at a box of the picture (expert → outcome, tasks → input, same input/different output → model, moves → environment, compounds → the loop) |
| 7 | Freeze what you can, repeat the rest, record it all | 09 | none |
| 8 | Stack checks like slices of Swiss cheese | 10 | **New visual** (below) |

### Does it work? (12)

Principles first, then per task type.

| # | Slide | From | Change |
|---|---|---|---|
| 9 | NEW: Compare against a golden | new | The benchmark words: a golden is an input plus what counts as right; a test set is a set of goldens; tools call them test cases, references or goldens. "What counts as right" can be an answer, a list of IDs, an end state or tests |
| 10 | A test set is a sample | 12 | **Drop the axes** (below); generic cluster labels |
| 11 | Your users know tasks you don't | 13 + backup 37 | Where goldens come from: beta testers, production transcripts, bug reports; start with twenty |
| 12 | A golden two experts agree on | 15 | Cut to the trap and the two-expert test. The "who works on topic X / names everyone" example goes; it moves to the per-task slides |
| 13 | Cheapest grader first | 16 | Code, model judge, people. Plus the one principle from 17: check the outcome, then only the key steps |
| 14 | A model as judge, and who checks it | 18 | none |
| 15 | One run proves nothing | 19 | Average, pass@k, pass^k, unchanged; the per-task slides then say which to use |
| 16 | NEW: Retrieval | 24, 45 | Golden: query → the right document or chunk IDs. Grader: code (hit@k, recall@k, reciprocal rank). No golden? Generate the question from the chunk: the chunk is its own golden |
| 17 | NEW: Answers | 17, 18 | Golden: question → the facts the answer must contain (or a rubric, or nothing: reference-free). Grader: code for the facts you can match, a judge for grounding and the rest |
| 18 | When it acts, check what it changed | 20 | Generic, no WHAT IF pill. Golden: request → expected end state plus what must not happen. Grader: code on the state, should and shouldn't cases, simulated user. Count with pass^k |
| 19 | When it runs code, check what it produced | 21 | Generic, no WHAT IF pill. Golden: instruction → tests that must pass (fail-to-pass and pass-to-pass). Grader: run the tests in a clean room. Count with pass@k when a person reviews |
| 20 | NEW (optional): One table | new | The four rows side by side: task, golden, grader, count. A recap the speaker can skip |

### Why? (3)

| # | Slide | From | Change |
|---|---|---|---|
| 21 | Trace every run | 28 + backup 42 | Generic, with the Phoenix screen from 42 as the example trace |
| 22 | Read the traces, note the first mistake | 14 | Moved here: reading, grouping and counting is error analysis |
| 23 | Name the mistake, then check for it | 30 generic + backup 43 | Poor context, skipped call, premature "done", ignored tool error, each with the detector that flags it |

### Fix (0)

No slide: one click on the loop says the fix (context, tools, a skill) is other modules' job. See decision 1.

### Better or worse? (4)

| # | Slide | From | Change |
|---|---|---|---|
| 24 | Was it the change, or the world? | 31 generic + backup 44 | Same snapshot, both versions, several runs; every result carries a label, cost included |
| 25 | Better where you aimed, nothing else broke | 32 generic | Hill and gate = capability and regression tests; the gate is a test suite in CI |
| 26 | Every failure becomes a new test | 11 | Its "loop mapping" click goes: the loop now is the structure |
| 27 | Remember: the loop | 22 | One principle per station |

### Part 2: the knowledge agent once round the loop (8)

| # | Slide | From | Change |
|---|---|---|---|
| 28 | How one team did it: the knowledge agent | 03 + 23 | The agent is introduced here, not in the intro |
| 29 | Start with the tools | 24 | Applies slide 16; doesn't re-explain generating questions |
| 30 | Users find what the benchmark can't | 25 + 26 | The complaint appears here |
| 31 | Turn the complaint into a golden, and count | 27 | "Answer key" → golden |
| 32 | Where the 2023 paper got lost | 29 + 30 | The trace, the two checks, the fix in one line |
| 33 | Was it the fix, or the data? | 31 | Applies slide 24 |
| 34 | Better where we aimed, nothing else broke | 32 | Applies slide 25; 41 plus hers |
| 35 | The loop, filled in | 33 | Last click: the day it acts or runs code, use slides 18 and 19 |

### Close (2)

36 Your turn (34), 37 Thank you (35).

### Cut or back to backups

- 04 (three stages): cut from the intro; the per-task slides replace it. Decision 2.
- 17 (outcome, not path): folded into 13 and 17.
- 48 (takeaways): stays a backup; it repeats 27 and 35.
- Backups that stay: 36, 38–41, 46, 47. Moved into the main line: 37, 42, 43, 44 (merged into the slides above).

## The two visuals

- **Swiss cheese (8).** Replace the three side-by-side slices with the classic picture: three slices drawn on a diagonal in perspective, each with its own holes. Build: each slice appears alone with its label and its reason tags, then the three slide together into one diagonal stack, then an arrow (a problem) passes through the holes of the first two and stops at the third.
- **Task map (10).** Drop both axes and their labels: the point is sampling, and the dimensions confused people twice now. Just dots crowding into clusters, a hidden cluster, and the sample (a few dots per cluster). `TaskMap.vue` already has a `bare` option that hides the axes; generic cluster labels replace the knowledge-agent ones.

## Vocabulary

- **Golden** replaces "answer key" everywhere (15, 17, 24, 27, 33, 34, 48). Golden is DeepEval's word, not an industry standard ([DeepEval datasets](https://deepeval.com/docs/evaluation-datasets)), so slide 9 says once that tools also call it a test case, a reference or an expected output (Ragas: `reference`, `reference_context_ids`, [Ragas](https://docs.ragas.io/en/stable/concepts/metrics/available_metrics/context_precision/)).
- It fits Anthropic's words: a task is an input plus success criteria, which is the golden ([Anthropic](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)).
- Per task type, sources for the slides: acting agents graded on the end state ([Sierra, τ-bench](https://sierra.ai/blog/benchmarking-ai-agents)); code graded by fail-to-pass and pass-to-pass tests ([SWE-bench](https://www.swebench.com/SWE-bench/guides/evaluation/)); reference-free metrics when there is no golden ([DeepEval metrics](https://deepeval.com/docs/metrics-introduction)); capability versus regression evals for hill and gate ([Anthropic](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)). Recall@k and MRR still need a citation.

## Conflicts with `docs/rework-story.md`

- The knowledge agent and its three stages leave the intro; the WHAT IF pills go.
- Part 1 is ordered by station, not by concept, so traces, named mistakes, hill and gate get their one home in Part 1, and Part 2 only points back.
- The 30–35 budget becomes about 37, by choice: "Does it work?" grows by four slides.
- I'll update the story doc's Part 1/Part 2 and the dedup map to match, so it stays the source of the rules.

## Order of work, with checkpoints

1. You approve this plan and the decisions below.
2. Update `docs/rework-story.md`, then `outline.md` (the source of truth per the README). Checkpoint: you read the outline.
3. Rebuild pages and `slides.md` from the outline: moves and generic rewrites first, then the four new slides, then the two visuals.
4. Check: `npm run dev` builds clean, each slide renders at 16:9 without overflow, a grep finds no "answer key", "WHAT IF" or knowledge-agent mention in Part 1, and no internal links in notes.

## Decisions (Nov 18)

1. **Fix:** one short slide. It says the how is other modules, and asks the questions the trace should answer: better tools? better context management? is the data missing? a better model?
2. **Slide 04 (three stages):** removed.
3. **Per task type:** one slide per task (search, answer, act, run code). The optional table slide is dropped.
4. **Term:** "reference" everywhere, replacing both "answer key" and "golden". Slide 9 says once that tools also call it a golden, an expected output or ground truth.

These decisions override the tables above where they differ.
