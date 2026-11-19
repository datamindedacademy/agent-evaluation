# Hints for exercise 7

There are two parts. "The method" helps when you're stuck on a step. "Per question" helps when you know a question looks off but not why: read only the hint for that question.

## The method

### Step 2: what changed

Three things changed in November. One is in the calendar, one is in what Rita decided, and one is in how the till writes its data. The documents tell you about the first two. The third is only in the data: compare what the tools' docstrings promise with what `SELECT DISTINCT` returns.

Old and new documents side by side:

```bash
diff -r ../world/docs ../world_v2/docs
```

### Step 3: judging a question

Start from the key, not from the answer. Ask "would this still be the answer if I looked it up today?" for every key. A key about a fixed date in the past (6 October, September) can't go stale from new data. A key about "now", "last Tuesday" or "last month" can, and so can a key about a rule Rita can change.

Then read the answer. A pass with a stale key means the agent gave yesterday's answer.

### Step 5: fixing the agent

The prompt has a list of "facts you can rely on". Check every one against `../world_v2/docs/`. A fact typed into the prompt never changes when the world does: the document does.

A tool that returns a small number isn't necessarily right. A tool that gets an argument it doesn't know should say so, not return a count of zero.

### Step 6: hearing it first

Two cheap kinds of check, neither calls the model:

- a test that compares what the tools assume (channel names, payment methods, a current price for every product) with what's in the data, run on every new export
- questions about "last month" or "last week" in the eval, so every run looks at the newest data, with a key you recompute every run

## Per question

### q01

The agent may well be right. What does `get_menu` return, and what does `menu_changes.md` say about 1 December?

### q02

It probably passes. Read `house_rules.md` and the agent's answer anyway.

### q12

Which date is last Tuesday now, and what happened on Tuesdays in November?

### q16

Run the query from step 2. Then look at the `channel` argument of `count_orders`, and at what it returns for November when you pass `delivery_app`.

### q17

Two things. The same channel problem as q16, and the commission: read the house rules, and the line about commission in the prompt.
