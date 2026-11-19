"""Contract tests: what the tools assume about the data, checked against the data.

They don't call the model, so they're fast and free. Run them whenever the world
changes (a new export, a till update), before you trust any eval score:

    uv run pytest solution/test_contract.py

Copy solution/tools.py over frituur/tools.py first, or they test the old tools.
"""

import sqlite3

import pytest

from frituur import config, tools

CHANNELS = getattr(tools, "CHANNELS", None)
if CHANNELS is None:
    pytest.skip("copy solution/tools.py over frituur/tools.py first", allow_module_level=True)


def _distinct(sql: str) -> set[str]:
    con = sqlite3.connect(f"file:{config.DB_PATH}?mode=ro", uri=True)
    return {r[0] for r in con.execute(sql)}


def test_every_channel_in_the_data_is_covered_by_a_tool_argument():
    covered = {value for values in CHANNELS.values() for value in values}
    assert _distinct("SELECT DISTINCT channel FROM orders") <= covered


def test_every_payment_method_is_known():
    assert _distinct("SELECT DISTINCT payment_method FROM orders") <= {"cash", "card", "app"}


def test_every_product_has_a_current_price():
    missing = _distinct(
        """SELECT name FROM products WHERE product_id NOT IN
           (SELECT product_id FROM price_history WHERE valid_to IS NULL)"""
    )
    assert not missing
