"""Tests for the detectors in eval/detectors.py. Run them with: uv run pytest"""

import json

from eval.detectors import detect


def step(tool: str, result: str, **arguments) -> dict:
    return {"tool": tool, "arguments": arguments, "result": result}


def test_a_month_of_orders_is_cut_off():
    orders = json.dumps([{"order_id": i} for i in range(250)])
    assert "cut-off result" in detect([step("get_orders", orders, start_date="2026-09-01", end_date="2026-09-30")], "")


def test_one_day_of_orders_is_not_cut_off():
    orders = json.dumps([{"order_id": i} for i in range(34)])
    assert "cut-off result" not in detect([step("get_orders", orders, start_date="2026-10-06", end_date="2026-10-07")], "")


def test_an_empty_list_is_an_empty_result():
    assert "empty result" in detect([step("get_orders", "[]", start_date="2026-10-06", end_date="2026-10-06")], "")


def test_an_unknown_product_is_an_empty_result():
    assert "empty result" in detect([step("get_allergens", "No product called 'Joppie'.", product_name="Joppie")], "")


def test_the_same_call_twice():
    call = step("get_menu", "[]")
    assert "same call twice" in detect([call, call], "")


def test_a_date_in_the_wrong_year():
    assert "wrong year" in detect([step("get_orders", "[]", start_date="2024-10-27", end_date="2024-10-28")], "")


def test_a_date_in_the_right_year():
    assert "wrong year" not in detect([step("get_orders", "[]", start_date="2026-10-27", end_date="2026-10-28")], "")
