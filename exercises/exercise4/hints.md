# Hints for exercise 4

There are two parts. "The method" helps when you're stuck on a step: how to read the log, group it, write a task, or find a general fix. "The held-out questions" helps when you know a question fails but not why: read only the hint for that question.

## The method

### Step 2: reading the log

Write the symptom, not only the cause. "Missed the review from Saturday", not "get_feedback has an off-by-one". The cause comes in step 5. Answers with a thumbs up can be wrong too, and so can answers without any feedback.

Grouping the notes. Aim for two to three groups. If a group has one note, it's probably part of a bigger one. If a group mixes "wrong number" and "says it has no data", split it.

### Step 3: writing your own tasks

Start from the data. Run a query, find a fact, then write the question that has it as its answer. Reviews are in `feedback`, and every review belongs to an order (`feedback.order_id`). Deliveries from suppliers are in `purchases`.

Pick the cheapest grader. `number` for a value with a tolerance, `contains_all` for a name, `all` for both.

### Steps 5 and 6: finding a general fix

Who does the maths? Averaging 31 ratings by hand, or subtracting sales from deliveries for every snack, is the model's weakest skill. Which part of the work could a tool do instead?

One question or a family? Compare `top_snack(month)` and `busiest_day(year)` with a tool that answers questions about any period and grouping. A read-only SQL tool fixes all four held-out questions, and brings its own risks: what could go wrong?

A general fix that breaks the tuned questions. That's the gate doing its job. Look at the trace of the question that broke before you undo the fix.

## The held-out questions

h01, average rating in September. Count the reviews the agent averaged and compare with the answer key. Then read `get_feedback` in `frituur/tools.py`: what does `end_date` mean? It's the same trap as `get_orders` in exercise 3.

h02, delivery app versus counter. A review belongs to an order (`feedback.order_id`), and the order knows its channel (`orders.channel`). Can any tool connect the two? What does `get_feedback` return?

h03, left over. Deliveries are in the `purchases` table, one line per snack per delivery, with the snack's name in `description`. Sales are in `order_lines`, and a menu contains snacks too (`combo_components`). Which tool can read the deliveries? No tuned question ever asked about them, so nobody built one.

h04, ran out. This one needs two kinds of data: the reviews tell you *what* ran out, the deliveries tell you how much was bought. Read the trace: which tool did the agent use, and does that tool answer the question that was asked? An agent that grabs the nearest tool and answers confidently is worse than one that says it can't.
