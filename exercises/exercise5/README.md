# Simplify the agent (exercise 5, bonus)

Six months later, every fix has added a line to the prompt or a new tool. The assistant now has twelve tools that overlap and a prompt full of facts. It works, mostly, and nobody dares to touch it. I see this pattern in most production agents, and sooner or later they need a clean-up. That clean-up is only safe because you can prove it.

Work in this folder, with Phoenix running:

```bash
cd exercises/exercise5
```

The agent in `frituur/` is the one you inherited in exercise 4. `questions.yaml` now holds all 19 questions: the 15 from before, and the four from exercise 4 in a third suite, `heldout`. You've looked at those four and tuned on them, so they aren't held-out anymore. From now on they guard against regressions, like the others.

## Steps

1. Run all 19 questions and write the score of every suite and the tokens in `results.md`:

   ```bash
   uv run eval run --label baseline --repeats 2
   ```

2. Review the agent like a colleague would. Read `frituur/system_prompt.md` and `frituur/tools.py`, and the traces of a few questions in Phoenix:

   - Which tools answer the same kind of question, and which one does the model grab by mistake? Look at h04.
   - Which prompt lines are facts that already live in the documents or the database?
   - `Today is Sunday 1 November 2026` is typed into the prompt. That line is wrong tomorrow. `config.TODAY` holds the world's date.
   - Where do mistakes hurt most (e.g. allergens, customer data)? Those deserve a specific tool. Where would one general tool do, for example for every question about numbers?

3. Simplify: fewer, more general tools, and a prompt that says *where* answers are instead of *what* they are. A read-only SQL tool over a few views is a common pattern. If you build one, make sure it can't read what it shouldn't (`customers.phone`, `customers.email`), and that a runaway query stops.

4. Prove it after every change:

   ```bash
   uv run eval run --label <what-you-changed> --repeats 2
   uv run eval compare
   ```

   Before every run, write in `results.md` what you expect. After it, check that every suite held by more than noise, what the detectors say, and what happened to the tokens per run. The simpler agent isn't automatically the cheaper one.

Stuck? Read `hints.md`.
