---
layout: default
outline: 43k
tag: 'Lab'
---

# Stuck on exercise 3?

<!--
The failing questions, from the quickest fix to the slowest. Start at the top and fix three from different lines. If they're still stuck after "where to look":

- q13: add the customer-data rule with its reason to the prompt.
- q11 and q12: add "Today is {today}." and, for last Tuesday, {last_seven_days}.
- q07: get_orders leaves out the end date; include it and say so in the description.
- The documents: describe them where the model sees them, and let get_allergens point to menu_changes.md for renamed products.
- A month of orders: a tool that counts and adds up in SQL, grouping from a fixed list, never the model's text in the query.
- q04: put the allergens in get_menu.
- q05: also collect the allergens of the products inside a menu.

A broken gate: compare its trace before and after. A wobbling gate: run that question five times before and after.
-->

<ul class="lab-hints">
  <li><b>Where do I start?</b>q11, q12 and q13: the prompt is missing today's date or a rule.</li>
  <li><b>Still stuck after 20 minutes?</b>Open <code>hints.md</code>.</li>
</ul>
