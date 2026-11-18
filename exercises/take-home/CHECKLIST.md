# Monday: evals for your own agent

What you did with Rita's assistant, as a list to work through for your own agent. You don't need all of it on day one. Steps 1 to 5 are a good first week.

## 1. Find the tasks where your users are

- [ ] Export 30 to 100 real conversations or traces. Not only the ones with a complaint: most people never click thumbs down.
- [ ] For each one, write down only the **first** thing that went wrong, in your own words.
- [ ] Group the notes that mean the same thing, name each group in words a user would use, and count.
- [ ] The biggest groups become your first 20 tasks. Twenty today beat two hundred next quarter.

## 2. Write down what "right" means

- [ ] For every task, an answer key: the value, the list, or the checks a right answer must pass. Look it up in the data yourself.
- [ ] Give the task to a colleague. If you'd grade an answer differently, fix the task, not the agent.
- [ ] Add tasks where the right move is to refuse, and tasks that only *look* like they should be refused. An agent that refuses everything must not score well.

## 3. Use the cheapest grader that works, and test it

- [ ] Code first: a number, a set, a date, a refusal. The database state for an agent that acts.
- [ ] Grade 20 answers by hand, compare with the grader, and count false passes and false fails separately. A false pass is the dangerous one.
- [ ] Put every disagreement in a unit test for the grader.
- [ ] An LLM judge only where no code check can work. One yes/no question per criterion, a model from another family, and checked on hand labels it was not tuned on: at least 80% agreement, and stable when asked again.

## 4. Repeat, and know your noise

- [ ] Ask every task at least three times.
- [ ] Run the same thing twice without changing anything. The difference is your noise: a change has to beat it.
- [ ] Report pass^k (passed every time) for what users rely on, not only pass@k.
- [ ] With few tasks, every one counts for several points. More tasks make the score steadier; more repeats make each task steadier.

## 5. Two suites, and a gate in CI

- [ ] A hill: tasks the agent mostly fails today. You climb it.
- [ ] A gate: tasks it already gets right. It stays green. A task that passes reliably graduates from the hill to the gate, and so does every task that once failed for a real user.
- [ ] Safety tasks are all-must-pass, never an average.
- [ ] Run the gate on every pull request (`eval-gate.yml` in this folder).

## 6. Improve from traces, one change at a time

- [ ] Before you run, write down what you expect the change to do, and what would make you undo it.
- [ ] Read the traces of what fails, and name the cause.
- [ ] Turn every cause you find into a detector over the traces, so the next run finds it for you.
- [ ] Keep a set of tasks you never tune on. When you've looked at them, they join the gate and you need new ones from production.

## 7. Label every result

- [ ] Record what produced a score: model, provider, prompt, tools, agent code, eval code, data, questions, settings, commit.
- [ ] Freeze what you can (the date, a copy of the data) and repeat what you can't.
- [ ] Record cost and time next to the score. Same score at three times the bill is not the same agent.
