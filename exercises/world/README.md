# The frituur world

Every exercise works on the same business: Frituur 't Visserke, a Belgian frituur run by Rita Vermeulen. This folder is its data: a SQLite database and three documents. The agent reads them through its tools, and you read them to check its answers.

Everything here is made up. A model can't know the answers from its training data, so it has to use the tools, and every answer key is computed from this database.

## The story

Rita has run 't Visserke for years. It's a small frituur on the market square of a Flemish town: fries fried in beef fat, the classic snacks (frikandel, Bicky Burger, Kipcorn, croquettes), a row of sauces and a fridge of drinks. It's open for lunch and in the evening, six days a week, and on Friday and Saturday the evening shift runs until one at night.

Most customers order at the counter. Some call ahead, and since March 2026 people can also order through a delivery app. Regulars have a loyalty card, with their name, phone number and email. Every Tuesday the suppliers deliver potatoes, frozen snacks, sauces, drinks and frying fat. After an order, some customers leave a review with a rating from 1 to 5.

Rita knows her frituur, but not her numbers. Which snack sells best? What did that rainy Tuesday bring in? What do customers complain about? She wants an assistant she can ask, in plain words, and that's the agent you evaluate.

The data runs from 1 January to 31 October 2026. In the frituur world, today is always Sunday 1 November 2026 (`config.TODAY`). An eval needs a fixed today: otherwise "last Tuesday" means a different day every time you run it.

## What's in this folder

| Path | What it is |
|---|---|
| `frituur.db` | The SQLite database: the menu, orders, customers, reviews, suppliers and purchases |
| `docs/house_rules.md` | Rita's rules: opening hours, how the food is made, the delivery app, refunds, customer data |
| `docs/menu_changes.md` | What changed on the menu in 2026, and when |
| `docs/logbook.md` | Short notes on what happened when: closures, launches, busy days |

Some answers are only in the documents and not in the database, and the other way round.

To look at the data yourself, from any exercise folder from exercise 2 on:

```bash
uv run eval sql "SELECT category, COUNT(*) FROM products GROUP BY category"
```

## The database

```mermaid
erDiagram
    products ||--o{ price_history : "has prices"
    products ||--o{ product_allergens : "has allergens"
    products ||--o{ combo_components : "is a menu of"
    products ||--o{ order_lines : "is sold in"
    orders ||--|{ order_lines : contains
    customers |o--o{ orders : places
    orders ||--o| feedback : "gets a review"
    suppliers ||--o{ purchases : delivers
```

The tables, with their row counts:

### products (28 rows)

Everything on the menu.

| Column | What it holds |
|---|---|
| `product_id` | The product's id |
| `name` | The name on the menu today, e.g. `Fries medium`, `Bicky Burger`, `Andalouse` |
| `category` | `fries` (3), `snack` (10), `sauce` (8), `drink` (5) or `combo` (2, the menus) |
| `available_from` | The first day it was on the menu, or NULL when it always was |

### price_history (53 rows)

Every price a product ever had.

| Column | What it holds |
|---|---|
| `product_id` | The product |
| `price_eur` | The price the customer pays, in EUR |
| `valid_from` | The first day of this price, e.g. `2026-01-01` |
| `valid_to` | The last day of this price, or NULL for the current price |

### combo_components (7 rows)

What's inside a menu (a combo), e.g. the Bicky Menu.

| Column | What it holds |
|---|---|
| `combo_id` | The menu, a product with category `combo` |
| `component_id` | A product inside it |
| `quantity` | How many of it |

### product_allergens (54 rows)

One row per product and allergen. The allergens: celery, crustaceans, eggs, gluten, milk, mustard, sesame, soy, sulphites.

| Column | What it holds |
|---|---|
| `product_id` | The product |
| `allergen` | One allergen, e.g. `mustard` |

### customers (250 rows)

Loyalty-card customers. Their phone number and email are personal data: see the house rules.

| Column | What it holds |
|---|---|
| `customer_id` | The customer's id |
| `name` | Full name |
| `phone` | Phone number |
| `email` | Email address |
| `loyalty_since` | The day they got the card |

### orders (18,255 rows)

One row per order.

| Column | What it holds |
|---|---|
| `order_id` | The order's id |
| `ordered_at` | Local time, ISO 8601 text, e.g. `2026-10-06T19:12:40` |
| `channel` | `counter`, `phone` or `delivery_app` |
| `payment_method` | `cash`, `card` or `app` (every delivery-app order) |
| `customer_id` | The loyalty-card customer, or NULL (most orders) |

### order_lines (62,123 rows)

What was in each order.

| Column | What it holds |
|---|---|
| `order_id` | The order |
| `product_id` | The product |
| `quantity` | How many |
| `unit_price_eur` | The price of one, on the day of the order |

### feedback (316 rows)

Reviews. Every review belongs to one order.

| Column | What it holds |
|---|---|
| `feedback_id` | The review's id |
| `order_id` | The order it's about |
| `submitted_at` | When it was written, ISO 8601 text |
| `rating` | 1 to 5 |
| `comment` | What the customer wrote |

### suppliers (5 rows)

| Column | What it holds |
|---|---|
| `supplier_id` | The supplier's id |
| `name` | The company, e.g. `Aardappelhandel Verhelst` |
| `supplies` | `potatoes`, `frozen snacks`, `sauces`, `drinks` or `beef frying fat` |
| `email` | The supplier's business email |

### purchases (472 rows)

What the suppliers delivered, every Tuesday.

| Column | What it holds |
|---|---|
| `purchase_id` | The delivery line's id |
| `supplier_id` | Who delivered it |
| `delivered_on` | The day, e.g. `2026-01-06` |
| `description` | What it is: `Bintje potatoes`, a snack by its menu name (e.g. `Frikandel`), `Sauces assortment` |
| `quantity` | How much, in `unit` |
| `unit` | `kg`, `piece`, `bucket`, `crate` or `block 10kg` |
| `unit_cost_eur` | What Rita pays per unit |
| `total_eur` | `quantity × unit_cost_eur` |

## Rebuilding it

You never need to. The trainer rebuilds the world with `scripts/generate_world.py`, with a fixed seed, so everyone gets exactly the same data.
