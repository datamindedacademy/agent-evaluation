# The world moved on (exercise 7)

It's Tuesday 1 December 2026. Nobody has touched the assistant since exercise 4: same prompt, same tools, same model. Rita still says the answers feel off lately. The agent didn't change, but the frituur did, and so did the data underneath it. An eval score is only true for the world it ran against.

Work in this folder, with Phoenix running:

```bash
cd exercises/exercise7
```

The agent in `frituur/` is the colleague's agent from exercise 4, with one difference: the prompt now gets today's date from `config.TODAY` instead of having it typed in. It runs against `world_v2/`, the frituur's data and documents as they are today. `questions.yaml` holds the 15 questions you know and two more Rita asks every month (q16, q17), with the answer keys as they were written on 1 November.

## Steps

1. Run the questions twice: once against the world as it was on 1 November, once against today's. Only the world differs between the two runs, so the difference is what the world did to the agent. Write both pass rates in `results.md`:

   ```bash
   FRITUUR_WORLD=../world FRITUUR_TODAY=2026-11-01 uv run eval run --label november --repeats 2
   uv run eval run --label december --repeats 2
   uv run eval compare
   ```

2. Find out what changed in the world. Nothing in `frituur/` changed, so look outside it: the documents in `../world_v2/docs/` (the logbook is a good start), and the data itself:

   ```bash
   uv run eval sql "SELECT channel, COUNT(*) FROM orders WHERE ordered_at >= '2026-11-01' GROUP BY channel"
   ```

   Write every change you find in `results.md`.

3. Judge every question, also the ones that pass. For each one, decide whether the agent's answer is right in today's world, and whether the answer key is. That gives four outcomes:

   | Agent | Key | What it means | What you fix |
   |---|---|---|---|
   | right | right | fine | nothing |
   | right | stale | a false fail | the key |
   | wrong | right | a real regression | the agent |
   | wrong | stale | a false fail, or worse: a false **pass** when both are wrong the same way | both |

   A passing question isn't proof of anything when its key is stale. Read the traces in Phoenix for every question you put in the last three rows, and match each one with a change from step 2.

4. Fix the stale answer keys in `questions.yaml`. Look up every new answer in the data or the documents, the same way the old keys were made, and run again. This is the score Rita actually gets:

   ```bash
   uv run eval run --label new-keys --repeats 2
   ```

5. Fix the agent for the real regressions, one change at a time, and prove each fix:

   ```bash
   uv run eval run --label <what-you-changed> --repeats 2
   uv run eval compare
   ```

   Before every run, write in `results.md` what you expect.

6. Make sure you hear about the next change before Rita does. Some changes break the agent without a single error. Write down, for every change from step 2, what would have caught it on the day it happened. A test on the data the tools rely on? A question that's about last month instead of a fixed month? Build one of them.

Stuck? Read `hints.md`.
