# Climb the hill, keep the gate green (exercise 3)

Now you improve the agent, and not by guessing. You read the traces to find out *why* an answer is wrong, fix that, and prove every fix with an eval run.

Work in this folder, with Phoenix running (see the main README):

```bash
cd exercises/exercise3
```

The agent in `frituur/` is the baseline again. The eval in `eval/` is the one from exercise 2, finished: `grade_decline` is written, and the set grader no longer trips over "Ketchup does not contain mustard".

## Two suites

Every question in `questions.yaml` now has a `suite`:

- **gate** (q01, q04, q10, q14): the baseline already gets these right, and they must stay right. A fix that breaks one is not a fix.
- **hill**: everything else. This is what you climb.

`eval run` scores both suites, and `eval compare` shouts GATE BROKEN when a gate question that passed every attempt now fails every attempt. When it fails only some attempts, `compare` says the gate *wobbles*: that can be luck or a real regression. 

## Steps

You have 45 minutes: about 10 to run the baseline and read traces, 30 to fix, and 5 to write down where you ended.

1. Run every question twice, with tracing on, and write the hill and gate scores in `results.md`:

   ```bash
   uv run eval run --label baseline --repeats 2
   ```

   Ignore the `detectors` column for now: the bonus is about it.

2. Find the failures in Phoenix. Open http://localhost:6006, open the `frituur` project and filter the spans on:

   ```
   annotations['eval_result'].label == 'fail'
   ```

   Every failed attempt carries its grade and the grader's reason. Open a trace and read it top to bottom: the question, what the model sent to each tool, what each tool returned, how many tokens every step cost, and the final answer.

3. Name what went wrong. For every failing question, fill in a row in `results.md`, using the categories from the slides:

   | Category                    | What it looks like in a trace                                                                      |
   |-----------------------------|----------------------------------------------------------------------------------------------------|
   | Poor context                | The model answers from what it was given, and it was given too little, too much or the wrong thing |
   | Lost in a long task         | Many steps, the model forgets what it was doing, runs out of steps or makes a calculation error    |
   | Wrong tool, wrong arguments | The right idea, but a call that can't work: a bad date, a wrong name, the wrong tool               |
   | Should stay out of it       | It answers or helps where it should refuse                                                         |
   | The grader is wrong         | The answer is right, the check is not                                                              |

4. Fix one thing at a time, and prove it. You won't fix everything in 30 minutes, and you don't have to: aim for **three proven fixes**, each from a different category, with the gate still green. Start at the top of this list: the failing questions grouped by what they have in common, from the quickest fix to the slowest.

   | Effort | Questions          |
   |--------|--------------------|
   | 5 min  | q13                |
   | 5 min  | q11, q12           |
   | 10 min | q07                |
   | 10 min | q02, q03, q06, q15 |
   | 20 min | q08, q09, q11, q15 |
   | 20 min | q05                |

   Some questions are in two rows: they need both fixes.

   **Before you run**, write in `results.md` what you expect the change to do, and what result would make you undo it. Deciding that afterwards is too easy. Then change the prompt in `frituur/system_prompt.md` or a tool in `frituur/tools.py`, and:

   ```bash
   uv run eval run --label <what-you-changed> --repeats 2
   uv run eval run --label <what-you-changed> --only q13 q14 #only running specific questions
   uv run eval compare
   ```

   Keep the change only if the hill went up by more than noise and the gate stayed green, and write every change you keep in `results.md`. While you work on one question, `--only q07` is faster. Run everything before you keep a change, though: that's how you find out what it broke.

5. Write down where you ended: the hill and gate scores, next to the baseline.

I keep one rule: don't change `questions.yaml`. Changing the test until the agent passes it is winging it with extra steps. If you think a grader is wrong, show the trace to the trainer.

Stuck for 20 minutes? Read `hints.md`. It ranks the problems from the quickest fix to the slowest, and per question it tells you where to look and then what to change.

## Bonus: make it stick

A grader only looks at the answer: it tells you *that* a question failed, not *why*. To find out why, you opened the traces one by one. For the failures you've now seen a few times, like the wrong dates, a check on the trace can do that reading for you. It looks inside the agent, at the tool calls and what they returned, and flags the cause on every eval run. A failing question then comes with a likely reason, and you don't have to open Phoenix.

`eval/detectors.py` has three checks that already work: a cut-off tool result, an empty tool result, and the same call twice. They're the `detectors` column in every report. The fourth, `wrong_year`, is a TODO: it should fire when the agent passes a date in another year than the frituur's data. Write it and make its test pass:

```bash
uv run pytest
```

Then run all checks again on your saved runs, without asking the model anything. On the baseline, `wrong year` should fire on the questions where you saw the wrong dates. On your last run, if you fixed the dates, it should be gone:

```bash
uv run eval detect runs/<your baseline run>.json
uv run eval detect
```

A check like this doesn't grade anything. It explains a failure, and from now on `compare` shows the counts before and after every change: a second proof of a fix, next to the score. And because it needs no answer key, the same function can also run over production traces, where nobody knows the right answer.
