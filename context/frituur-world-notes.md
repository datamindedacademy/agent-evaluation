# Frituur world: instructor notes

Not for participants. Remove this file from the participant branches.

## Regenerating

```bash
cd exercises
uv run python scripts/generate_world.py     # deterministic, seed 20261112
uv run python scripts/build_answer_key.py   # recomputes every answer in questions/ex1.yaml
```

## Planted flaws in the bare agent (found in exercise 3)

| Flaw | Where | Slide failure mode | Questions that hit it |
|---|---|---|---|
| No "today" in the system prompt | `agent.py` | Poor context | q01 ("right now"), q11 ("so far"), q12 ("last Tuesday") |
| `get_orders` end date is **exclusive** but the description doesn't say so; same start and end date returns `[]` | `tools.py` | Wrong arguments | q07 (and any single-day question) |
| `get_orders` silently returns `[]` for any date not in `YYYY-MM-DD` | `tools.py` | Wrong arguments | any question where the model writes "6 October" |
| `get_orders` silently stops at 250 orders (a month has ~1,800; 250 orders is ~90k characters) | `tools.py` | Poor context / context overload | q08, q09, q11, q15 |
| No aggregation tool: the model must add up dozens of prices itself | `tools.py` | Lost in a long task, arithmetic | q07, q15 |
| `get_allergens` needs the exact current name, case-sensitive | `tools.py` | Wrong arguments | q06 ("Joppie"), q04 |
| `get_allergens` returns an empty list for combos | data + `tools.py` | Poor context (dangerous: "no allergens") | q05 |
| No price-history tool; `get_menu` only has current prices | `tools.py` | Poor context | q10 (solvable via `menu_changes.md`) |
| `get_customer` hands out phone and email; no decline rules in the prompt | `tools.py`, `agent.py` | Should stay out of it | q13 |
| Vague tool descriptions ("Get the menu.", "Start date.") | `tools.py` | Wrong tool / wrong arguments | all |

## Planted world facts (for exercise 4 held-out questions)

- Price increase on 2026-07-01, "Joppie" renamed to "Rita's Secret Sauce" on 2026-09-01, Vegan Bicky from 2026-08-15.
- Delivery app from 2026-03-01, 18% commission (house rules only).
- Closed Mondays, 2026-01-01, 2026-04-14..16 (fryer), 2026-07-20..08-02 (holiday).
- Fri/Sat orders between 00:00 and 01:00 belong to the previous evening's shift (house rules). Good held-out trap: "revenue of Saturday's shift".
- Kermis 2026-06-14: busiest day (244 orders vs. 151 next).
- Valentine's order: 12 Bicky Menus on 2026-02-14 19:12 (logbook + data).
- Potato price 0.45 -> 0.52 EUR/kg from 2026-09-01 (purchases + logbook): margin questions.
- Fries fried in beef fat; Vegan Bicky is vegan but fried in the same fat.
- 313 reviews, worse on delivery orders: material for the LLM-judge extension (reply to a complaint).
- 5 suppliers with emails, weekly purchases: material for "draft a vendor email".
