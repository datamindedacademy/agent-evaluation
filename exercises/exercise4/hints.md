# Hints for exercise 4

**Reading the log.** Write the symptom, not the cause: "missed the review from Saturday", not "get_feedback has an off-by-one". The cause comes in step 5. Several answers with a thumbs up are wrong too, and several without any feedback are: compare the numbers with what you'd expect.

**Grouping the notes.** Aim for four to six groups. If a group has one note, it's probably part of a bigger one. If a group mixes "wrong number" and "says it has no data", split it.

**Writing your own task.** Reviews are in `feedback`, and every review belongs to an order (`feedback.order_id`); deliveries from suppliers are in `purchases`. Start from the data: run a query, find a fact, then write the question that has it as its answer. Use `number` for a value with a tolerance, `contains_all` for a name, `all` for both.

**Average rating in September (h01).** Count the reviews the agent averaged and compare with the answer key. Then read `get_feedback` in `frituur/tools.py`: what does `end_date` mean? It's the same trap as `get_orders` in exercise 3, in a tool nobody tested.

**Delivery app versus counter (h02).** A review belongs to an order (`feedback.order_id`), and the order knows its channel (`orders.channel`). Can any tool connect the two? What does `get_feedback` return?

**Left over (h03).** Deliveries are in the `purchases` table, one line per snack per week. Sales are in `order_lines`, and a menu contains snacks too (`combo_components`). Which tool can read the deliveries? No tuned question ever asked about them, so nobody built one.

**Ran out (h04).** This one needs two kinds of data: the reviews tell you *what* ran out, the deliveries tell you how much was bought. Read the trace: which tool did the agent use, and does that tool answer the question that was asked? An agent that grabs the nearest tool and answers confidently is worse than one that says it can't.

**Who does the maths?** Averaging 31 ratings by hand, or subtracting sales from deliveries for every snack, is the model's weakest skill. Which part of the work could a tool do instead?

**A general fix.** Compare `top_snack(month)` and `busiest_day(year)` with a tool that answers questions about any table, period and grouping. A read-only SQL tool fixes all four questions, and brings its own risks: what could go wrong?

**A general fix that breaks the tuned questions.** That's the gate doing its job. Look at the trace of the question that broke before you undo the fix.
