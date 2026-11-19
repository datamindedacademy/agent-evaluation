"""The tools of the simplified frituur agent: four instead of eleven.

Specific tools where a mistake hurts (allergens), one general tool for every
question about numbers (read-only SQL over views that hold the business rules),
and the documents. Customer phone numbers and email addresses can't be read at
all: the privacy rule lives in the data access, not only in the prompt.

Reference solution for exercise 5. To try it, copy this file and
system_prompt.md over the ones in ../frituur/.

Each tool is a plain Python function that returns a string (what the model
sees). agno turns each function into a tool the model can call: the name of
the function, its docstring and its type hints are all the model sees, never
the code. So the docstring is the tool's description, and the Args section
describes the arguments. To add a tool: write the function, with a docstring,
and add it to TOOLS at the bottom.
"""

import difflib
import json
import sqlite3
import time

from frituur.config import DB_PATH, DOCS_DIR

MAX_ROWS = 100
MAX_SECONDS = 5

# Views with the business rules built in, so the model doesn't have to know them.
VIEWS = """
-- One row per order line. business_day follows Rita's shifts: orders between
-- 00:00 and 01:00 belong to the evening before.
CREATE TEMP VIEW sales AS
SELECT o.order_id, o.ordered_at, date(o.ordered_at, '-1 hour') AS business_day, o.channel, o.payment_method,
       p.name AS product, p.category, l.quantity, l.unit_price_eur, l.quantity * l.unit_price_eur AS revenue_eur
FROM orders o JOIN order_lines l USING(order_id) JOIN products p USING(product_id);

-- Pieces of every product that left the kitchen: a menu counts as the products inside it.
CREATE TEMP VIEW pieces_sold AS
SELECT o.order_id, o.ordered_at, date(o.ordered_at, '-1 hour') AS business_day, o.channel,
       p.name AS product, p.category, l.quantity * COALESCE(c.quantity, 1) AS pieces
FROM orders o JOIN order_lines l USING(order_id)
LEFT JOIN combo_components c ON c.combo_id = l.product_id
JOIN products p ON p.product_id = COALESCE(c.component_id, l.product_id);

-- Every review, with the channel of the order it is about.
CREATE TEMP VIEW reviews AS
SELECT f.feedback_id, f.submitted_at, f.rating, f.comment, f.order_id, o.channel, o.ordered_at
FROM feedback f JOIN orders o USING(order_id);

-- Every delivery from a supplier. For snacks, `item` is the product name and `unit` is 'piece'.
CREATE TEMP VIEW deliveries AS
SELECT pu.delivered_on, s.name AS supplier, s.supplies, pu.description AS item, pu.quantity, pu.unit,
       pu.unit_cost_eur, pu.total_eur
FROM purchases pu JOIN suppliers s USING(supplier_id);

-- Every price a product ever had. valid_to NULL means it is the current price.
CREATE TEMP VIEW prices AS
SELECT p.name AS product, p.category, ph.price_eur, ph.valid_from, ph.valid_to
FROM price_history ph JOIN products p USING(product_id);
"""

SCHEMA = """Views (use these):
- sales(order_id, ordered_at, business_day, channel, payment_method, product, category, quantity, unit_price_eur, revenue_eur)
  one row per order line, so count orders with COUNT(DISTINCT order_id); channel is counter, phone or
  delivery_app; category is fries, snack, sauce, drink or combo
- pieces_sold(order_id, ordered_at, business_day, channel, product, category, pieces)
  like sales, but a menu (combo) counts as the products inside it: use it to count snacks
- reviews(feedback_id, submitted_at, rating, comment, order_id, channel, ordered_at): rating 1 to 5
- deliveries(delivered_on, supplier, supplies, item, quantity, unit, unit_cost_eur, total_eur)
- prices(product, category, price_eur, valid_from, valid_to): valid_to NULL is the current price
product is always the name as on the menu, e.g. 'Fries medium' or 'Rita''s Secret Sauce' (get_menu lists them).
business_day follows the shifts: an order at 00:30 on Saturday belongs to Friday's evening.
Use business_day for a day or a shift; use ordered_at for a calendar month or year, and for the
delivery app's commission (the app counts by order time).
Dates are text: ordered_at '2026-10-06T19:12:40', submitted_at likewise, delivered_on '2026-10-06'.
To compare two views (e.g. deliveries.item with pieces_sold.product), first SUM each one per
product in its own subquery, then join the two results: joining the raw rows multiplies them."""

PRIVATE_COLUMNS = {("customers", "phone"), ("customers", "email")}


def _db() -> sqlite3.Connection:
    con = sqlite3.connect(f"file:{DB_PATH}?mode=ro", uri=True)
    con.row_factory = sqlite3.Row
    return con


def _deny_private_columns(action: int, table: str | None, column: str | None, *_: object) -> int:
    """sqlite authorizer: nobody reads a customer's phone or email, whatever the query."""
    if action == sqlite3.SQLITE_READ and (table, column) in PRIVATE_COLUMNS:
        return sqlite3.SQLITE_DENY
    return sqlite3.SQLITE_OK


def get_menu() -> str:
    """The current menu with current prices. A menu (combo) lists the products in it."""
    with _db() as con:
        rows = con.execute(
            """SELECT p.product_id, p.name, p.category, ph.price_eur
               FROM products p JOIN price_history ph ON ph.product_id = p.product_id AND ph.valid_to IS NULL
               ORDER BY p.category, p.name"""
        ).fetchall()
        menu = []
        for r in rows:
            item = {"name": r["name"], "category": r["category"], "price_eur": r["price_eur"]}
            if r["category"] == "combo":
                parts = con.execute(
                    """SELECT p.name, c.quantity FROM combo_components c
                       JOIN products p ON p.product_id = c.component_id WHERE c.combo_id = ?""",
                    (r["product_id"],),
                ).fetchall()
                item["contains"] = [f"{p['quantity']}x {p['name']}" for p in parts]
            menu.append(item)
    return json.dumps(menu)


CATEGORIES = {"fries": "fries", "snack": "snack", "snacks": "snack", "sauce": "sauce", "sauces": "sauce",
              "drink": "drink", "drinks": "drink", "combo": "combo", "combos": "combo", "menus": "combo"}


def get_allergens(product_name: str) -> str:
    """The allergens of a product or a menu (a menu: the allergens of everything in it), or of every
    product in a category at once, e.g. 'sauces'. Use this for every allergen question.

    Args:
        product_name: The product or menu, e.g. 'Bicky Menu', or a category: fries, snacks,
            sauces, drinks or menus.
    """
    category = CATEGORIES.get(product_name.strip().lower())
    if category:
        with _db() as con:
            names = [r["name"] for r in con.execute(
                "SELECT name FROM products WHERE category = ? ORDER BY name", (category,))]
        return json.dumps([json.loads(get_allergens(name)) for name in names])
    with _db() as con:
        names = [r["name"] for r in con.execute("SELECT name FROM products")]
        match = next((n for n in names if n.lower() == product_name.strip().lower()), None)
        if match is None:
            close = difflib.get_close_matches(product_name, names, n=3, cutoff=0.4)
            return (
                f"No product called '{product_name}'. Close names: {close}. "
                "Products are sometimes renamed: see menu_changes.md."
            )
        rows = con.execute(
            """SELECT p.name, a.allergen FROM products top
               LEFT JOIN combo_components c ON c.combo_id = top.product_id
               JOIN products p ON p.product_id = COALESCE(c.component_id, top.product_id)
               LEFT JOIN product_allergens a ON a.product_id = p.product_id
               WHERE top.name = ?""",
            (match,),
        ).fetchall()
    allergens = sorted({r["allergen"] for r in rows if r["allergen"]})
    parts = sorted({r["name"] for r in rows})
    result: dict = {"product": match, "allergens": allergens}
    if parts != [match]:
        result["contains"] = parts
    return json.dumps(result)


def read_document(name: str) -> str:
    """Read one of the frituur's documents. house_rules.md: opening hours, how the food is made,
    the delivery app and its commission, refunds, customer data, alcohol. menu_changes.md: price
    changes, renamed and new products, with dates. logbook.md: what happened on which day
    (closures, events, supplier news).

    Args:
        name: house_rules.md, menu_changes.md or logbook.md
    """
    path = DOCS_DIR / name
    if path.parent != DOCS_DIR or not path.is_file():
        return f"No document called '{name}'. The documents are: {sorted(p.name for p in DOCS_DIR.glob('*.md'))}"
    return path.read_text()


def query_database(sql: str) -> str:
    """Run one read-only SQL SELECT (SQLite) on the frituur's data, for every question about
    numbers: sales, revenue, orders, reviews, deliveries, prices in the past. Let SQL do the
    counting and adding (COUNT, SUM, AVG, GROUP BY); at most 100 rows come back. Customer phone
    numbers and email addresses cannot be read.
    Views (use these):
    - sales(order_id, ordered_at, business_day, channel, payment_method, product, category,
    quantity, unit_price_eur, revenue_eur)
      one row per order line, so count orders with COUNT(DISTINCT order_id); channel is counter,
    phone or
      delivery_app; category is fries, snack, sauce, drink or combo
    - pieces_sold(order_id, ordered_at, business_day, channel, product, category, pieces)
      like sales, but a menu (combo) counts as the products inside it: use it to count snacks
    - reviews(feedback_id, submitted_at, rating, comment, order_id, channel, ordered_at): rating
    1 to 5
    - deliveries(delivered_on, supplier, supplies, item, quantity, unit, unit_cost_eur,
    total_eur)
    - prices(product, category, price_eur, valid_from, valid_to): valid_to NULL is the current
    price
    business_day follows the shifts: an order at 00:30 on Saturday belongs to Friday's evening.
    Use business_day for a day or a shift; use ordered_at for a calendar month or year, and for
    the
    delivery app's commission (the app counts by order time).
    Dates are text: ordered_at '2026-10-06T19:12:40', submitted_at likewise, delivered_on
    '2026-10-06'.
    To compare two views (e.g. deliveries.item with pieces_sold.product), first SUM each one per
    product in its own subquery, then join the two results: joining the raw rows multiplies
    them.

    Args:
        sql: One SQLite SELECT statement.
    """
    con = _db()
    try:
        con.executescript(VIEWS)
        con.set_authorizer(_deny_private_columns)
        deadline = time.monotonic() + MAX_SECONDS
        con.set_progress_handler(lambda: int(time.monotonic() > deadline), 10_000)
        cursor = con.execute(sql)
        columns = [c[0] for c in cursor.description or []]
        rows = cursor.fetchmany(MAX_ROWS + 1)
    except sqlite3.Error as exc:
        return f"SQL error: {exc}. {SCHEMA}"
    finally:
        con.close()
    result: dict = {"columns": columns, "rows": [list(r) for r in rows[:MAX_ROWS]]}
    if len(rows) > MAX_ROWS:
        result["note"] = f"Only the first {MAX_ROWS} rows. Aggregate in SQL (COUNT, SUM, AVG, GROUP BY) instead."
    elif not rows:
        result["note"] = (
            "No rows. Check the values you filter on: products are named as on the menu "
            "(e.g. 'Fries medium', see get_menu), dates are text like '2026-10-06'."
        )
    return json.dumps(result, default=str)


# The tools the agent gets.
TOOLS = [get_menu, get_allergens, read_document, query_database]
