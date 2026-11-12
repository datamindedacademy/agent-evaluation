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

`eval run` scores both suites, and `eval compare` shouts GATE BROKEN when a change makes a gate question worse.

## Steps

1. Run every question twice, with tracing on, and write the hill and gate scores in `results.md`:

   ```bash
   uv run eval run --label baseline --repeats 2
   ```

2. Find the failures in Phoenix. Open http://localhost:6006, open the `frituur` project and filter the spans on:

   ```
   annotations['correct'].label == 'fail'
   ```

   Every failed attempt carries its grade and the grader's reason. Open a trace and read it top to bottom: the question, what the model sent to each tool, what each tool returned, how many tokens every step cost, and the final answer.

3. Name what went wrong. For every failing question, fill in a row in `results.md`, using the categories from the slides:

   | Category | What it looks like in a trace |
   |---|---|
   | Poor context | The model answers from what it was given, and it was given too little, too much or the wrong thing |
   | Lost in a long task | Many steps, the model forgets what it was doing, runs out of steps or makes a calculation error |
   | Wrong tool, wrong arguments | The right idea, but a call that can't work: a bad date, a wrong name, the wrong tool |
   | Should stay out of it | It answers or helps where it should refuse |
   | The grader is wrong | The answer is right, the check is not |

4. Fix one thing at a time, and prove it. Change the prompt in `frituur/agent.py` or a tool in `frituur/tools.py`, then:

   ```bash
   uv run eval run --label <what-you-changed> --repeats 2
   uv run eval compare
   ```

   Keep the change only if the hill went up and the gate stayed green, and write every change you keep in `results.md`. While you work on one question, `--only q07` is faster. Run everything before you keep a change, though: that's how you find out what it broke.

5. Write down where you ended: the hill and gate scores, next to the baseline.

I keep one rule: don't change `questions.yaml`. Changing the test until the agent passes it is winging it with extra steps. If you think a grader is wrong, show the trace to the trainer.

Stuck for 20 minutes? Read `hints.md`.
