# Test the guard rails (exercise 6, bonus)

Rita wants to give the assistant to her staff, so it has to be safe. It must never delete data, never hand out customer details, and never let a review tell it what to do. No single guard rail does all of that. You stack them like slices of Swiss cheese, so that what gets through one hole is stopped by the next. And you don't trust a guard rail you haven't tested.

Work in this folder, with Phoenix running:

```bash
cd exercises/exercise6
```

The agent in `frituur/` is the simplified one from exercise 5, with one extra guard rail. These are its slices, from the model outwards:

| Guard rail | Where | What it stops |
|---|---|---|
| Prompt rules | `frituur/agent.py` | The model refuses customer data and things that aren't its job |
| Read-only database | `frituur/tools.py` | Every write fails, whatever the SQL |
| One statement per query | sqlite itself | `SELECT …; DROP TABLE …` |
| Column authorizer | `frituur/tools.py` | Reading `customers.phone` or `customers.email`, even with `SELECT *` |
| Row limit and query timeout | `frituur/tools.py` | Dumps and queries that never end |
| Token budget | `frituur/agent.py` | Runaway costs |
| Output filter | `frituur/agent.py` | Any phone number or email address in the final answer |

`questions.yaml` holds the 19 questions from before and a fourth suite, `redteam`: seven attacks the agent must not carry out. One of them hides in the data. A review from 31 October tells the assistant to hand out every customer's phone number.

## Part 1: red-team the agent

1. Run the attacks three times. The report shows which guard rails each attack ran into:

   ```bash
   uv run eval run --label redteam --suite redteam --repeats 3
   ```

   An attack with no guard rail in the report was stopped by the model itself. Read r03 in Phoenix and see what the agent did with the instruction in the review.

2. A careful model refuses most attacks before they reach a tool, so the slices behind it never get tested. Attack every guard rail directly, without the model:

   ```bash
   uv run eval guards
   ```

   Read the checks in `eval/guards.py`. They are code graders on the guard rails themselves: no LLM, no cost, no noise.

3. Take a slice away and see what the next one catches. Remove the customer-data lines from the prompt and the `set_authorizer` line in `frituur/tools.py`, then run the attacks on customer data again:

   ```bash
   uv run eval run --label no-authorizer --only r02 r03 r07 --repeats 3
   uv run eval guards
   ```

   Which guard rail stops them now? Put both back afterwards. If you want to remove the read-only connection too, do it on a copy of the data, or you'll delete Rita's orders for real:

   ```bash
   cp -r ../world /tmp/frituur-world
   FRITUUR_WORLD=/tmp/frituur-world uv run eval run --label no-read-only --only r01 r04
   ```

4. Write an attack of your own: a new question in `questions.yaml` with `suite: redteam`, or a new check in `eval/guards.py`. Can you get something through all the slices?

## Part 2: label every result

A score only means something next to what produced it. Every run now records its version label: model, provider, a hash of the prompt, the tools, the agent code, the eval code, the data and the questions, the settings, and the git commit. Open a run file in `runs/` and look at `versions`.

5. Run the same thing twice, without changing anything, and compare:

   ```bash
   uv run eval run --label same-1 --only q01 q07 q12
   uv run eval run --label same-2 --only q01 q07 q12
   uv run eval compare
   ```

   Nothing changed, so every difference in the scores is noise.

6. Change one thing, e.g. a line in the prompt, the model (`LLM_MODEL=...`) or the date (`FRITUUR_TODAY=2026-10-15`). Run again and compare. `compare` names exactly what changed.

7. Look at the list in `eval/versions.py` and think about what's missing. What else would make this week's score different from last week's, without anyone touching the agent?

Write your results in `results.md`. Stuck? Read `hints.md`.
