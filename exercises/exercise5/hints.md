# Hints for exercise 5

**Where to start.** Count the tools that read orders: `get_orders`, `count_orders`, `revenue`, `top_snack`, `busiest_day`. Five tools for one table. What would one tool that takes a question about any table look like?

**A read-only SQL tool.** Open the database read-only (`mode=ro`), so writing fails. sqlite's `set_authorizer` can refuse to read single columns, whatever the query, and `set_progress_handler` can stop a query that runs too long. Return at most a hundred rows and tell the model to aggregate in SQL.

**Business rules.** These belong in the data, not in the model's head. The model doesn't know that an order at 00:30 belongs to the evening before, or that a menu contains a Bicky Burger. A few views can: a sales view with a `business_day` column, a view that counts the snacks inside menus, a reviews view with the order's channel. Describe them in the tool description.

**Allergens.** Don't move these to SQL: mistakes here make people sick. Make the specific tool better instead: a menu should give the allergens of everything in it, and a name it doesn't know should point to the renamed products in `menu_changes.md`.

**Dates.** Take today from `config.TODAY`. The model is bad at working out which day "last Tuesday" was: give it the last seven days with their weekdays and their `YYYY-MM-DD` form, so it can copy instead of compute.

**What still fails.** Read its traces. Joins that multiply rows ("4,558,271 left over"), `COUNT(*)` on order lines instead of orders, an invented commission because it didn't open the house rules: you fix each one with a sentence in a tool description or the prompt.
