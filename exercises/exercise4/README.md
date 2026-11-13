# Real users showed up (exercise 4)

At the end of exercise 3 the assistant scored well on its 15 questions, and Rita uses it every day. Business is fine, but the reviews are slipping, so she wants to improve her customer service. She wants to know which complaints keep coming back, what she throws away and what she runs out of. Nobody tested any of that. `questions_heldout.yaml` holds four of those questions, two of each kind (`type`):

- **review ratings**: how customers rate us, and whether that depends on how they order
- **stock and waste**: what we bought too much of, and what we ran out of. One of these needs the reviews and the deliveries together.

Same frituur, same data, new kinds of questions.

Work in this folder, with Phoenix running:

```bash
cd exercises/exercise4
```

The agent in this folder is the result of exercise 3, built by a colleague. It climbed the hill, and you inherited it. If you'd rather test your own agent from exercise 3, run the same commands from `../exercise3` and add `--questions ../exercise4/questions_heldout.yaml` to the held-out runs.

## Steps

1. Get the score you'd report. Run the questions the agent was tuned on:

   ```bash
   uv run eval run --label tuned --repeats 2
   ```

2. Get the score Rita gets. Run the held-out questions:

   ```bash
   uv run eval run --label heldout --questions questions_heldout.yaml --repeats 2
   ```

   Write both pass rates in `results.md` and look at the gap.

3. Find out why. Open the failing held-out questions in Phoenix and read the traces. Then look at what your colleague changed: `SYSTEM_PROMPT` in `frituur/agent.py` and the tools added to `frituur/tools.py` (`count_orders`, `revenue`, `top_snack`, `busiest_day`). For each kind of question:

   - Review ratings: there is a tool for reviews, yet the answers are wrong. Check whether the tool hands over the wrong slice of the data, or leaves the model adding up a long list by itself.
   - Stock and waste: every delivery is in the database, yet the agent says it has no access to it. Look at what it does instead, and whether it ever answers confidently with the wrong tool.
   - Your colleague's fixes made the tuned questions pass. Decide whether they were built for those questions, or for the kinds of questions Rita asks.

4. Make one fix general, and prove it on both sets. Pick the failure you think Rita will hit most, and fix it so it answers the whole family of questions, not just these two. Then run both sets again and compare each with its previous run:

   ```bash
   uv run eval run --label general-fix --repeats 2
   uv run eval compare
   uv run eval run --label general-fix-heldout --questions questions_heldout.yaml --repeats 2
   uv run eval compare
   ```

   A good general fix moves the held-out score up without breaking the tuned questions.

5. Discuss. You've now looked at the held-out questions and tuned on them, so they aren't held-out anymore. What do you do with them, and where do the next ones come from?

Stuck for 15 minutes? Read `hints.md`. Want to clean up the agent itself? That's exercise 5.

## Grade a reply with an LLM judge (bonus)

Rita wants the assistant to write a reply to the Kipcorn complaint, so she can post it under the review. A reply has no exact answer: code can check whether certain words are in it, and that's about all. The question is in `questions_bonus.yaml`.

1. Let the agent write the reply a few times, and read the replies:

   ```bash
   uv run eval run --label reply --questions questions_bonus.yaml --repeats 3
   ```

2. Check a code grader before you trust it. `code_grading` in `questions_bonus.yaml` is the obvious attempt: the reply must mention "sorry" and "Kipcorn". `judge_check.yaml` holds seven replies I labelled by hand. Compare:

   ```bash
   uv run eval judge-check
   ```

   Look at the replies where the code grader disagrees with the label. What can't a list of words see?

3. The `grading` of the question uses an LLM judge (`eval/judge.py`). It asks one yes/no question per criterion, and the reply passes only if every answer is yes. `judge-check` shows how often the judge agrees with the labels. Add a reply of your own to `judge_check.yaml` that you think will fool the judge, and try it.

4. Now read the replies from step 1 again, with the judge's reasons next to them. Which criterion fails, and is that the reply's fault or the agent's?

The judge is a model too, so it costs tokens and it can be wrong. `JUDGE_MODEL=<another model>` lets you try a different judge than the agent.

## Swap the model (bonus)

Leaderboards rank models on someone else's tasks. Rank them on yours: run both sets with another model and compare scores, tokens and time.

```bash
LLM_MODEL=<another model> LLM_PROVIDER= uv run eval run --label other-model --repeats 2
LLM_MODEL=<another model> LLM_PROVIDER= uv run eval run --label other-model-heldout --questions questions_heldout.yaml --repeats 2
```

`LLM_PROVIDER=` (empty) lets OpenRouter pick a provider for that model. Compare your ranking with the one the leaderboards gave you.
