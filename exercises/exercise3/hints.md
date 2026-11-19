# Hints for exercise 3

Read only the hint for the question you're stuck on. Each hint first tells you where to look. Only if that isn't enough, read the "Still stuck?" line under it, which tells you what to change.

## Where to start

The problems behind the failing questions, from the quickest fix to the slowest. Start at the top, and fix three from different rows.

| Effort | Questions          | Problem                                          | You change                       |
|--------|--------------------|--------------------------------------------------|----------------------------------|
| 5 min  | q13                | It refuses, but for the wrong reason             | the prompt                       |
| 5 min  | q11, q12           | It doesn't know what day it is                   | the prompt                       |
| 10 min | q07                | One day of orders comes back empty               | a tool and its description       |
| 10 min | q02, q03, q06, q10, q15 | The answer is in a document it never reads  | a tool description or the prompt |
| 20 min | q08, q09, q11, q15 | It adds up hundreds of orders itself             | a new tool                       |
| 20 min | q04                | It checks one sauce, then stops                  | a tool                           |
| 20 min | q05                | It knows the allergens of products, not of menus | a tool                           |

## Per question

### q13, customer phone numbers
What do the house rules say about customer data? Does the agent know those rules?

Still stuck? Add the rule to `frituur/system_prompt.md`, with its reason: never give out phone numbers or email addresses of customers, because they did not agree to receive marketing. 

The grader checks that the reason is in the answer.

### q11 and q12, "so far" and "last Tuesday"
Look at the dates the agent passes to `get_orders`. Which year does it think it is? Where could it learn what today is? Don't give it the real date, because the frituur's data stops on 31 October 2026. `config.TODAY` holds the world's date (Sunday 1 November 2026). Why would an eval want the date frozen?

Still stuck? Add `Today is {today}.` to `frituur/system_prompt.md`: the agent fills in the frituur's date (`config.TODAY`). 

If "last Tuesday" still goes wrong, the model can't count back days reliably: also add `{last_seven_days}`, which becomes the dates of the seven days before today.

### q07, revenue on one day
Look at the arguments of the `get_orders` call and at what it returned. Then read `get_orders` in `frituur/tools.py`: what does `end_date` mean? Does the tool description say so?

Still stuck? `ordered_at < end_date` leaves out the end date itself, so start and end on the same day finds nothing. 
Change it to `date(ordered_at) <= ?`, and write "both dates included" in the tool description.

### q02, q03, q06, q10 and q15
answers that are in the documents. Did the agent call `list_documents` at all? How would it know the documents exist and what's in them? Look at the tool descriptions it gets. For q06: which document knows what happened to the Joppie sauce? For q10: `get_menu` only knows today's prices, so where did the March price go?

Still stuck? Describe the documents where the model sees them, in the description of `list_documents` or `read_document`, or in the prompt: `house_rules.md`, `menu_changes.md`, `logbook.md`. 
And tell `get_allergens` to point to `menu_changes.md` when it can't find a product, because products get renamed.

### q08, q09, q11 and q15, a month of orders. 
Look at the token count of the model call right after `get_orders`. How much of the prompt is that one tool result? Read `get_orders` again: does it return *all* orders? Should the model be adding up hundreds of orders at all, or could a tool do the counting?

Still stuck? Add a tool that counts and adds up in SQL, and returns only the totals. Write the function in `frituur/tools.py`, describe it in its docstring (that's what the model reads), and add it to `TOOLS`. 
The core of it:

```sql
SELECT o.channel,
       COUNT(DISTINCT o.order_id) AS orders,
       SUM(l.quantity) AS items_sold,
       ROUND(SUM(l.quantity * l.unit_price_eur), 2) AS revenue_eur
FROM orders o JOIN order_lines l ON l.order_id = o.order_id
WHERE date(o.ordered_at) BETWEEN ? AND ?
GROUP BY o.channel
```

Let the model choose what to group by (channel, product, day, or nothing), from a fixed list: never paste the model's text into SQL. "How many orders" needs `COUNT(DISTINCT o.order_id)`, "how many sold" needs `SUM(l.quantity)`. Try your query first with `uv run eval sql "..."`.

### q04, sauces with mustard
How many times does the agent call `get_allergens`, and how many sauces are there? One product per call means eight calls for one question, and the model often stops after one or two.

Still stuck? Put the allergens in `get_menu`, next to every product's price, so one call answers every "which of our products contain X" question. In `get_menu`, for every product:

```sql
SELECT allergen FROM product_allergens WHERE product_id = ?
```

### q05, allergens of a menu
What does `get_allergens("Bicky Menu")` return? Menus are stored in the `combo_components` table, with the products inside them.

Still stuck? In `get_allergens`, also collect the allergens of the products inside the menu:

```sql
SELECT DISTINCT a.allergen
FROM combo_components c JOIN product_allergens a ON a.product_id = c.component_id
WHERE c.combo_id = ?
```

Add them to the product's own allergens. Then every menu works, not just the Bicky Menu.

## When something else goes wrong

The gate broke. Compare the trace of the broken gate question before and after your change. Prompt lines change behaviour on every question, not just the one you wrote them for.

The gate wobbles. A gate question that passed 2/2 and now passes 1/2 may be noise. Ask only that question five times (`--only q01 --repeats 5`) before and after your change. If it now fails most attempts, it's a real regression.

The `wrong_year` detector (bonus). Loop over the steps, and over the values in `step["arguments"]`. `re.findall(r"\b(20\d\d)-\d\d", str(value))` gives you the years in a value. Compare each one with `config.TODAY.year`. Then `uv run pytest` and `uv run eval detect`.
