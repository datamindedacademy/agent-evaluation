---
layout: default
outline: 43n
tag: 'Lab'
---

# Stuck on exercise 4?

<!--
The method first; the notes have one hint per held-out question.

- h01, average rating in September: count the reviews it averaged; get_feedback drops the end date, the same trap as get_orders.
- h02, delivery app versus counter: a review belongs to an order and the order knows its channel; no tool connects the two.
- h03, left over: deliveries are in purchases, sales in order_lines, and menus contain snacks; no tool reads the deliveries.
- h04, ran out: needs the reviews for what ran out and the deliveries for how much was bought; read the trace, which tool did it use? An agent that grabs the nearest tool and answers confidently is worse than one that says it can't.

A read-only SQL tool fixes all four, and brings its own risks.
-->

<ul class="lab-hints">
  <li><b>Reading the log?</b>Write what went wrong, not why.</li>
  <li><b>Writing questions?</b>Start from a fact in the data: reviews are in <code>feedback</code>.</li>
</ul>
