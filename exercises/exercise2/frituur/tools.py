"""The tools the frituur agent can call.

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
    """Get the menu."""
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
            menu.append(item)
    return json.dumps(menu)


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


def get_feedback(start_date: str, end_date: str) -> str:
    """Get customer feedback between start_date and end_date.

    Args:
        start_date: Start date.
        end_date: End date.
    """
    start, end = _parse_date(start_date), _parse_date(end_date)
    if start is None or end is None:
        return "[]"
    with _db() as con:
        rows = con.execute(
            """
            SELECT f.feedback_id, f.submitted_at, f.rating, f.comment, f.order_id, o.customer_id
            FROM feedback f JOIN orders o ON o.order_id = f.order_id
            WHERE f.submitted_at >= ? AND f.submitted_at < ? ORDER BY f.submitted_at
            """,
            (start, end),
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
TOOLS = [get_menu, get_allergens, get_orders, get_feedback, get_customer, list_documents, read_document]
