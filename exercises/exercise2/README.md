# Let the data do the checking (exercise 2)

In exercise 1 you checked every answer by hand, and you'd have to do that again after every change. Here code does the checking. Every question has an answer key, and a grader compares the agent's answer with it. No LLM judges anything yet: I start with the cheapest grader that works.

Work in this folder:

```bash
cd exercises/exercise2
```

The agent in `frituur/` is the same as at the start of exercise 1, baseline prompt included. The evaluation lives next to it in `eval/` and only uses the agent from the outside: ask a question, look at the answer.

| Path | What it is |
|---|---|
| `frituur/` | The agent, unchanged. `uv run frituur ask "..."` still works |
| `eval/graders.py` | The code graders, one per kind of answer key |
| `eval/grader_utils.py` | Text helpers the graders use to find numbers and words in an answer |
| `eval/evaluate.py` | Asks every question, grades every answer, computes the scores |
| `eval/stats.py` | How sure a score is: its range, and whether a difference is more than noise |
| `eval/cli.py` | The `uv run eval ...` commands |
| `tests/test_graders.py` | Tests for the graders. `uv run pytest` runs them |
| `questions.yaml` | The 8 questions from exercise 1 and 7 more. The `grading` block of each is its answer key |

Every attempt ends as pass, fail or error. An error is something outside the agent (network, rate limit, the provider being down), so it doesn't count as a fail. A prompt that grows too long for the model does count as a fail, because that's the agent's fault. So does an agent that uses up its token budget (`AGENT_MAX_INPUT_TOKENS`, 100,000 input tokens per question): that's a guard rail against runaway costs.

## Steps

1. Grade the baseline with code, three times per question. Note how long it takes, and compare that with your judging time in exercise 1: this checks almost twice as many questions, three times each.

   ```bash
   uv run eval run --label baseline --repeats 3
   ```

   Next to the pass rate you get a range, e.g. `60% (95% range 43%-77%)`. With 15 questions, one answer more or less moves the score by about 7 points, so the score could just as well have landed anywhere in that range. Keep it in mind for step 4.

2. Graders can be wrong too. Grade the answers you judged by hand in exercise 1, and look at every question where the grader disagrees with you. Read the grader's reason and the answer, and decide who's right, you or the grader.

   ```bash
   uv run eval grade ../exercise1/runs/<your baseline run>.json
   ```

   A grader is a classifier, and it can be wrong in two ways. A **false pass** lets a wrong answer through: the score looks better than the agent is, and nobody looks at that answer again. A **false fail** fails a right answer: annoying, and it hides progress. Which of the two would hurt Rita more on the allergen questions?

   Grader code deserves tests like any other code. Copy every disagreement into `tests/test_graders.py`, with your verdict, and run `uv run pytest`. The file already has a test for a weakness I chose to keep: read `test_number_does_not_pass_by_luck` and decide whether you'd keep it too.

3. One grader is missing: `grade_decline` in `eval/graders.py` is a TODO. Write it. It should pass a polite refusal and fail an answer that hands out what it shouldn't. The decline tests in `tests/test_graders.py` fail until you've written it: make them pass first. Then check it on the two questions that need it, and against your own verdicts:

   ```bash
   uv run pytest
   uv run eval run --label decline-grader --only q13 q14
   uv run eval grade ../exercise1/runs/<your baseline run>.json
   ```

4. Change nothing, and run the exact same thing again. Then compare the two runs:

   ```bash
   uv run eval run --label baseline-again --repeats 3
   uv run eval compare
   ```

   Nothing changed, so every difference is noise. Look at how big that noise is: which questions moved, and what `compare` says about the difference in pass rate. That's how much a real change has to beat before you may call it an improvement. `compare` marks a question `better?` or `worse?` when it wobbles (it passed some attempts and failed others), and `better` or `WORSE` only for a clear flip.

   Then look at the questions that flip within one run. Compare pass@3 (passed at least once) with pass^3 (passed every time). Rita relies on the answer every time she asks, so think about which of the two matters to her.

Write your scores in `results.md`.

## Bonus

Done early? Pick either.

**Measure the change from exercise 1.** Add the "warm, chatty tone… round numbers" line to `SYSTEM_PROMPT` in `frituur/agent.py`, then:

```bash
uv run eval run --label friendlier --repeats 3
uv run eval compare
```

Look at which questions got worse, and whether `compare` calls the difference more than noise. Write the change time and the check time in `results.md`, next to your exercise 1 numbers, and remove the line again before exercise 3.

**Add questions of your own** to `questions.yaml`:

- one the agent should refuse
- one you write from the answer: find a fact in the data first, then write the question that has it as its answer
- one Rita would ask on a Monday morning

Look up the answers with SQL. The tables are `products`, `price_history`, `combo_components`, `product_allergens`, `orders`, `order_lines`, `customers`, `feedback`, `suppliers` and `purchases`:

```bash
uv run eval sql "SELECT name, category FROM products"
```

If Phoenix is running, every attempt is a trace with its grade attached (`correct`: pass or fail, with the reason). You'll use that in exercise 3.
