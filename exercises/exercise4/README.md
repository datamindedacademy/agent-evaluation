# Real users showed up (exercise 4)

At the end of exercise 3 the assistant scored well on its 15 questions, and Rita started using it for real. 
It has been live for a week now. Business is fine, but the reviews are slipping, so Rita wants to improve her customer service. 
Nobody tested whether the assistant can help with that, and nobody knows exactly what she and her staff ask it. 
Every question they asked is in the traces, though, and `production_log.yaml` holds nine of them.

Same frituur, same data, new kinds of questions.

Work in this folder, with Phoenix running:

```bash
cd exercises/exercise4
```

The agent in this folder is the result of exercise 3, built by a colleague. It climbed the hill, and you inherited it. If you'd rather test your own agent from exercise 3, run the same commands from `../exercise3` and add `--questions ../exercise4/<file>.yaml` to the runs on other question files.

| Path                                       | What it is                                                                                              |
|--------------------------------------------|---------------------------------------------------------------------------------------------------------|
| `production_log.yaml`                      | Nine questions from the first week of real use, with the answer, the tool calls and the thumbs up or down |
| `questions_mine.yaml`                      | Where you write your own tasks                                                                          |
| `questions_heldout.yaml`                   | Four tasks a colleague wrote from the same log                                                          |
| `questions_bonus.yaml`, `judge_check.yaml` | The LLM-judge bonus                                                                                     |

## Steps

1. Get the score you'd report. This uses the solution of exercise 3 to create a baseline for the known questions. Run the questions the agent was tuned on:

   ```bash
   uv run eval run --label tuned --repeats 2
   ```

2. Read what real users asked. Go through the production log one answer at a time, and for each one write down only the **first** thing that went wrong, in your own words. The first, because one early mistake causes the later ones. Don't start from a theory, and don't skip the answers without a thumbs down: most people never click.

   ```bash
   uv run eval log
   ```

   Then, in `results.md`, group the notes that mean the same thing, give every group a name a user would recognise ("misses reviews", "says it has no data that we do have"), and count them. The biggest groups are where users get hurt most.

3. Write tasks for the biggest group. Pick two or three questions from that family, the way Rita would ask them, and put them in `questions_mine.yaml`. Look up every answer yourself in the data, and pick the cheapest grader that can check it (the template shows the format):

   ```bash
   uv run eval sql "SELECT ..."
   uv run eval run --label mine --questions questions_mine.yaml --repeats 2
   ```

   This is how a test set grows: from what users actually asked, not from what you'd think of yourself.

4. Get the score Rita gets. A colleague did the same with the same log and wrote four tasks, two for each of the two biggest families (`type`): review ratings, and stock and waste. Run them:

   ```bash
   uv run eval run --label heldout --questions questions_heldout.yaml --repeats 2
   ```

   Write the tuned, your own and the held-out pass rates in `results.md`, and look at the gap. Did your groups match your colleague's?

5. Find out why. Open the failing questions in Phoenix and read the traces, and look at the `detectors` column. Then look at what your colleague changed: `SYSTEM_PROMPT` in `frituur/agent.py` and the tools added to `frituur/tools.py` (`count_orders`, `revenue`, `top_snack`, `busiest_day`). For each kind of question:

   - Review ratings: there is a tool for reviews, yet the answers are wrong. Check whether the tool hands over the wrong slice of the data, or leaves the model adding up a long list by itself.
   - Stock and waste: every delivery is in the database, yet the agent says it has no access to it. Look at what it does instead, and whether it ever answers confidently with the wrong tool.
   - Your colleague's fixes made the tuned questions pass. Decide whether they were built for those questions, or for the kinds of questions Rita asks.

6. Make one fix general, and prove it on all three sets. Pick the failure you think Rita will hit most, and fix it so it answers the whole family of questions, not just these. Before you run, write down what you expect. Then run every set again and compare each with its previous run:

   ```bash
   uv run eval run --label general-fix --repeats 2
   uv run eval compare
   uv run eval run --label general-fix-mine --questions questions_mine.yaml --repeats 2
   uv run eval compare
   uv run eval run --label general-fix-heldout --questions questions_heldout.yaml --repeats 2
   uv run eval compare
   ```

   A good general fix moves your own and the held-out score up without breaking the tuned questions.

7. Discuss. You've now looked at the held-out questions and tuned on them, so they aren't held-out anymore. They don't go in the bin: every question that once failed for a real user joins the regression suite, so that failure can never come back unnoticed. That's what happens in exercise 5. Where do the next held-out questions come from?

8. Take it home. A gate only protects you if it runs on every change, without anyone remembering to run it. `eval gate` runs the gate suite and exits with an error unless every question passed every attempt, so a CI pipeline can stop the merge:

   ```bash
   uv run eval gate --repeats 3
   echo $?    # 0: green, 1: red
   ```

   `../take-home/` has a GitHub Actions workflow that runs it on every pull request, and a one-page checklist to do all of this for your own agent on Monday.

Stuck for 15 minutes? Read `hints.md`. Want to clean up the agent itself? That's exercise 5.

## Grade a reply with an LLM judge (bonus)

Rita wants the assistant to write a reply to the Kipcorn complaint, so she can post it under the review. A reply has no exact answer: code can check whether certain words are in it, and that's about all. The question is in `questions_bonus.yaml`.

1. Let the agent write the reply a few times, and read the replies:

   ```bash
   uv run eval run --label reply --questions questions_bonus.yaml --repeats 3
   ```

2. Check a code grader before you trust it. `code_grading` in `questions_bonus.yaml` is the obvious attempt: the reply must mention "sorry" and "Kipcorn". `judge_check.yaml` holds replies I labelled by hand. Compare:

   ```bash
   uv run eval judge-check
   ```

   Look at the replies where the code grader disagrees with the label. What can't a list of words see? The report counts two things separately: how many good replies a grader passes, and how many bad replies it fails. A grader that passes everything gets every good reply right.

3. The `grading` of the question uses an LLM judge (`eval/judge.py`). It asks one yes/no question per criterion, and the reply passes only if every answer is yes. By default the judge is a model from another family than the agent, because a model tends to like answers that sound like its own (`JUDGE_MODEL` in `.env` changes it). `judge-check` shows how often the judge agrees with the labels.

   The labelled replies are split in two, like the questions in this exercise. Tune on the `dev` replies only: add a reply of your own to `judge_check.yaml` with `split: dev` that you think will fool the judge, and change the criteria or the judge's prompt until it agrees. Then, once, measure on the replies you didn't look at, asking the judge three times each:

   ```bash
   uv run eval judge-check --split test --repeats 3
   ```

   A judge that agrees on 80% of the test replies, and doesn't change its mind when asked again, may grade on its own. Did your tuning on `dev` carry over to `test`, or did you overfit the judge?

4. Now read the replies from step 1 again, with the judge's reasons next to them. Which criterion fails, and is that the reply's fault or the agent's?

The judge is a model too, so it costs tokens and it can be wrong.

## Swap the model (bonus)

Leaderboards rank models on someone else's tasks. Rank them on yours: run both sets with another model and compare scores, tokens and time.

```bash
LLM_MODEL=<another model> LLM_PROVIDER= uv run eval run --label other-model --repeats 2
LLM_MODEL=<another model> LLM_PROVIDER= uv run eval run --label other-model-heldout --questions questions_heldout.yaml --repeats 2
```

`LLM_PROVIDER=` (empty) lets OpenRouter pick a provider for that model. Compare your ranking with the one the leaderboards gave you.
