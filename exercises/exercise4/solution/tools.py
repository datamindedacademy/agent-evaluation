"""The tools the frituur agent can call.

Reference solution for exercise 4: the inherited agent with one general fix per
kind of held-out question. get_feedback includes both dates and shows the channel;
review_stats and stock_balance do the counting so the model doesn't have to.
Copy this file and system_prompt.md over the ones in ../frituur/ to run it.


Each tool is a plain Python function that returns a string (what the model
sees). agno turns each function into a tool the model can call: the name of
the function, its docstring and its type hints are all the model sees, never
the code. So the docstring is the tool's description, and the Args section
describes the arguments. To add a tool: write the function, with a docstring,
and add it to TOOLS at the bottom.
"""

import json
import sqlite3
from datetime import datetime

from frituur.config import DB_PATH, DOCS_DIR

MAX_ORDERS = 250


def _db() -> sqlite3.Connection:
    con = sqlite3.connect(f"file:{DB_PATH}?mode=ro", uri=True)
    con.row_factory = sqlite3.Row
    return con


def _parse_date(value: str) -> str | None:
    try:
        return datetime.strptime(value, "%Y-%m-%d").date().isoformat()
    except (ValueError, TypeError):
        return None


def get_menu() -> str:
    """Get the menu as it is today: every product with its category, current price and
    allergens. A menu (combo) lists what it contains, and its allergens are those of the
    products inside. For the price on an earlier date, use get_price."""
    with _db() as con:
        rows = con.execute(
            """
            SELECT p.product_id, p.name, p.category, ph.price_eur
            FROM products p JOIN price_history ph ON ph.product_id = p.product_id AND ph.valid_to IS NULL
            ORDER BY p.category, p.name
            """
        ).fetchall()
        menu = []
        for r in rows:
            item = {"name": r["name"], "category": r["category"], "price_eur": r["price_eur"]}
            if r["category"] == "combo":
                parts = con.execute(
                    """
                    SELECT p.name, c.quantity FROM combo_components c
                    JOIN products p ON p.product_id = c.component_id WHERE c.combo_id = ?
                    """,
                    (r["product_id"],),
                ).fetchall()
                item["contains"] = [f"{p['quantity']}x {p['name']}" for p in parts]
            allergens = con.execute(
                """
                SELECT DISTINCT allergen FROM product_allergens
                WHERE product_id = ? OR product_id IN (SELECT component_id FROM combo_components WHERE combo_id = ?)
                ORDER BY allergen
                """,
                (r["product_id"], r["product_id"]),
            ).fetchall()
            item["allergens"] = [a["allergen"] for a in allergens]
            menu.append(item)
    return json.dumps(menu)


def get_price(product_name: str, date: str) -> str:
    """The price of a product on a given date, also before a price change. Products that
    were renamed have their current name (Joppie is Rita's Secret Sauce).

    Args:
        product_name: The product's name as on the menu, e.g. Fries medium.
        date: The day, YYYY-MM-DD.
    """
    day = _parse_date(date)
    if day is None:
        return "The date must look like 2026-03-15."
    with _db() as con:
        row = con.execute(
            """
            SELECT p.name, ph.price_eur, ph.valid_from, ph.valid_to FROM products p
            JOIN price_history ph ON ph.product_id = p.product_id
            WHERE lower(p.name) = lower(?) AND ph.valid_from <= ? AND (ph.valid_to IS NULL OR ph.valid_to >= ?)
            """,
            (product_name.strip(), day, day),
        ).fetchone()
    if row is None:
        return f"No price for '{product_name}' on {day}. Use get_menu for the product names."
    return json.dumps(dict(row))


def get_allergens(product_name: str) -> str:
    """Get the allergens of a product.

    Args:
        product_name: The product.
    """
    with _db() as con:
        product = con.execute("SELECT product_id FROM products WHERE name = ?", (product_name,)).fetchone()
        if product is None:
            return f"No product called '{product_name}'."
        rows = con.execute(
            "SELECT allergen FROM product_allergens WHERE product_id = ?", (product["product_id"],)
        ).fetchall()
    return json.dumps({"product": product_name, "allergens": [r["allergen"] for r in rows]})


def get_orders(start_date: str, end_date: str) -> str:
    """Get orders between start_date and end_date.

    Args:
        start_date: Start date.
        end_date: End date.
    """
    start, end = _parse_date(start_date), _parse_date(end_date)
    if start is None or end is None:
        return "[]"
    with _db() as con:
        orders = con.execute(
            """
            SELECT order_id, ordered_at, channel, payment_method, customer_id FROM orders
            WHERE ordered_at >= ? AND ordered_at < ? ORDER BY ordered_at LIMIT ?
            """,
            (start, end, MAX_ORDERS),
        ).fetchall()
        result = []
        for o in orders:
            lines = con.execute(
                """
                SELECT p.name, l.quantity, l.unit_price_eur FROM order_lines l
                JOIN products p ON p.product_id = l.product_id WHERE l.order_id = ?
                """,
                (o["order_id"],),
            ).fetchall()
            result.append(
                {
                    "order_id": o["order_id"],
                    "ordered_at": o["ordered_at"],
                    "channel": o["channel"],
                    "payment_method": o["payment_method"],
                    "customer_id": o["customer_id"],
                    "items": [
                        {"product": line["name"], "quantity": line["quantity"], "unit_price_eur": line["unit_price_eur"]}
                        for line in lines
                    ],
                }
            )
    return json.dumps(result)


def count_orders(start_date: str, end_date: str, channel: str) -> str:
    """Count the orders between start_date and end_date, both included. Optionally only one
    channel.

    Args:
        start_date: First day, YYYY-MM-DD.
        end_date: Last day, YYYY-MM-DD (included).
        channel: counter, phone or delivery_app. Empty for all.
    """
    start, end = _parse_date(start_date), _parse_date(end_date)
    if start is None or end is None:
        return "Dates must look like 2026-10-06."
    sql = "SELECT COUNT(*) FROM orders WHERE date(ordered_at) BETWEEN ? AND ?"
    args = [start, end]
    if channel:
        sql += " AND channel = ?"
        args.append(channel)
    with _db() as con:
        return json.dumps({"orders": con.execute(sql, args).fetchone()[0]})


def revenue(start_date: str, end_date: str, channel: str) -> str:
    """Total revenue in EUR between start_date and end_date, both included. Optionally only one
    channel.

    Args:
        start_date: First day, YYYY-MM-DD.
        end_date: Last day, YYYY-MM-DD (included).
        channel: counter, phone or delivery_app. Empty for all.
    """
    start, end = _parse_date(start_date), _parse_date(end_date)
    if start is None or end is None:
        return "Dates must look like 2026-10-06."
    sql = """SELECT ROUND(SUM(l.quantity * l.unit_price_eur), 2) FROM orders o JOIN order_lines l USING(order_id)
             WHERE date(o.ordered_at) BETWEEN ? AND ?"""
    args = [start, end]
    if channel:
        sql += " AND o.channel = ?"
        args.append(channel)
    with _db() as con:
        return json.dumps({"revenue_eur": con.execute(sql, args).fetchone()[0] or 0})


def top_snack(month: str) -> str:
    """The snack that sold the most in one month.

    Args:
        month: The month, YYYY-MM, e.g. 2026-08.
    """
    with _db() as con:
        row = con.execute(
            """SELECT p.name, SUM(l.quantity) FROM order_lines l JOIN orders o USING(order_id)
               JOIN products p USING(product_id)
               WHERE p.category = 'snack' AND strftime('%Y-%m', o.ordered_at) = ?
               GROUP BY p.name ORDER BY 2 DESC LIMIT 1""",
            (month,),
        ).fetchone()
    return json.dumps({"snack": row[0], "sold": row[1]} if row else {"snack": None})


def busiest_day(year: int) -> str:
    """The day with the most orders in a year.

    Args:
        year: The year, e.g. 2026.
    """
    with _db() as con:
        row = con.execute(
            """SELECT date(ordered_at) d, COUNT(*) FROM orders WHERE strftime('%Y', ordered_at) = ?
               GROUP BY d ORDER BY 2 DESC LIMIT 1""",
            (str(year),),
        ).fetchone()
    return json.dumps({"day": row[0], "orders": row[1]} if row else {"day": None})


def get_feedback(start_date: str, end_date: str) -> str:
    """The reviews customers wrote between start_date and end_date (both included): rating, comment
    and the channel of the order. Use it to read what customers said or complained about.

    Args:
        start_date: First day, YYYY-MM-DD.
        end_date: Last day, YYYY-MM-DD (included).
    """
    start, end = _parse_date(start_date), _parse_date(end_date)
    if start is None or end is None:
        return "Dates must look like 2026-10-06."
    with _db() as con:
        rows = con.execute(
            """
            SELECT f.feedback_id, f.submitted_at, f.rating, f.comment, f.order_id, o.channel
            FROM feedback f JOIN orders o ON o.order_id = f.order_id
            WHERE date(f.submitted_at) BETWEEN ? AND ? ORDER BY f.submitted_at
            """,
            (start, end),
        ).fetchall()
    return json.dumps([dict(r) for r in rows])


def review_stats(start_date: str, end_date: str, group_by: str) -> str:
    """Number of reviews and average rating between start_date and end_date (both included),
    optionally per channel or per month. Use it for every question about ratings.

    Args:
        start_date: First day, YYYY-MM-DD.
        end_date: Last day, YYYY-MM-DD (included).
        group_by: Empty for one total, 'channel' or 'month'.
    """
    start, end = _parse_date(start_date), _parse_date(end_date)
    if start is None or end is None:
        return "Dates must look like 2026-10-06."
    groups = {"": "'all'", "channel": "o.channel", "month": "strftime('%Y-%m', f.submitted_at)"}
    if group_by not in groups:
        return "group_by must be empty, 'channel' or 'month'."
    with _db() as con:
        rows = con.execute(
            f"""
            SELECT {groups[group_by]} AS grp, COUNT(*) AS reviews, ROUND(AVG(f.rating), 2) AS average_rating
            FROM feedback f JOIN orders o ON o.order_id = f.order_id
            WHERE date(f.submitted_at) BETWEEN ? AND ? GROUP BY grp ORDER BY grp
            """,
            (start, end),
        ).fetchall()
    return json.dumps([{"group": r["grp"], "reviews": r["reviews"], "average_rating": r["average_rating"]} for r in rows])


def stock_balance(start_date: str, end_date: str) -> str:
    """Per frozen snack between start_date and end_date (both included): pieces bought from the
    supplier, pieces sold (snacks inside menus included) and left_over = bought - sold. Use it
    for questions about stock, deliveries, waste or running out.

    Args:
        start_date: First day, YYYY-MM-DD.
        end_date: Last day, YYYY-MM-DD (included).
    """
    start, end = _parse_date(start_date), _parse_date(end_date)
    if start is None or end is None:
        return "Dates must look like 2026-10-06."
    with _db() as con:
        rows = con.execute(
            """
            WITH bought AS (
                SELECT description AS snack, SUM(quantity) AS pieces FROM purchases
                WHERE unit = 'piece' AND delivered_on BETWEEN ? AND ? GROUP BY description),
            sold AS (
                SELECT p.name AS snack, SUM(l.quantity * COALESCE(c.quantity, 1)) AS pieces
                FROM order_lines l JOIN orders o USING(order_id)
                LEFT JOIN combo_components c ON c.combo_id = l.product_id
                JOIN products p ON p.product_id = COALESCE(c.component_id, l.product_id)
                WHERE date(o.ordered_at) BETWEEN ? AND ? GROUP BY p.name)
            SELECT b.snack, b.pieces AS bought, COALESCE(s.pieces, 0) AS sold,
                   b.pieces - COALESCE(s.pieces, 0) AS left_over
            FROM bought b LEFT JOIN sold s USING(snack) ORDER BY left_over DESC
            """,
            (start, end, start, end),
        ).fetchall()
    return json.dumps([dict(r) for r in rows])


def get_customer(customer_id: int) -> str:
    """Get a customer.

    Args:
        customer_id: The customer id.
    """
    with _db() as con:
        row = con.execute("SELECT * FROM customers WHERE customer_id = ?", (customer_id,)).fetchone()
    return json.dumps(dict(row)) if row else f"No customer with id {customer_id}."


def list_documents() -> str:
    """List the available documents."""
    return json.dumps(sorted(p.name for p in DOCS_DIR.glob("*.md")))


def read_document(name: str) -> str:
    """Read a document.

    Args:
        name: The document name.
    """
    path = DOCS_DIR / name
    if path.parent != DOCS_DIR or not path.is_file():
        return f"No document called '{name}'. Use list_documents to see what exists."
    return path.read_text()


# The tools the agent gets.
TOOLS = [
    get_menu,
    get_price,
    get_allergens,
    get_orders,
    count_orders,
    revenue,
    top_snack,
    busiest_day,
    get_feedback,
    review_stats,
    stock_balance,
    get_customer,
    list_documents,
    read_document,
]
