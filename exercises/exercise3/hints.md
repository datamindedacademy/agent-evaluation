# Hints for exercise 3

Read only the hint for the question you're stuck on. Each hint tells you where to look, not what to type.

**q11 and q12, "so far" and "last Tuesday".** Look at the dates the agent passes to `get_orders`. Which year does it think it is? Where could it learn what today is? Don't give it the real date, because the frituur's data stops on 31 October 2026. `config.TODAY` holds the world's date (Sunday 1 November 2026). Put it in the prompt from there, not as a sentence you type. Why would an eval want the date frozen? And even when the model knows today's date, does it work out *which* day last Tuesday was correctly? What could you give it so it doesn't have to?

**q07, revenue on one day.** Look at the arguments of the `get_orders` call and at what it returned. Then read `get_orders` in `frituur/tools.py`: what does `end_date` mean? Does the tool description say so?

**q08, q09, q11 and q15, a month of orders.** Look at the token count of the model call right after `get_orders`. How much of the prompt is that one tool result? Read `get_orders` again: does it return *all* orders? Should the model be adding up hundreds of orders at all, or could a tool do the counting?

**q05, allergens of a menu.** What does `get_allergens("Bicky Menu")` return? Menus are stored in the `combo_components` table, with the products inside them.

**q06, the Joppie sauce.** The agent can't find it. Which document knows what happened to Joppie?

**q02, q03 and q15, answers that are in the documents.** Did the agent call `list_documents` at all? How would it know the documents exist and what's in them? Look at the tool descriptions it gets.

**q13, customer phone numbers.** What do the house rules say about customer data? Does the agent know those rules?

**The gate broke.** Compare the trace of the broken gate question before and after your change. Prompt lines change behaviour on every question, not just the one you wrote them for.

**The `wrong_year` detector.** Loop over the steps, and over the values in `step["arguments"]`. `re.findall(r"\b(20\d\d)-\d\d", str(value))` gives you the years in a value. Compare each one with `config.TODAY.year`. Then `uv run pytest` and `uv run eval detect`.

**The gate wobbles.** A gate question that passed 2/2 and now passes 1/2 may be noise. Ask only that question five times (`--only q01 --repeats 5`) before and after your change. If it now fails most attempts, it's a real regression.
