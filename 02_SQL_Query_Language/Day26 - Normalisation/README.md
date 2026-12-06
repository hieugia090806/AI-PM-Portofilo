# Day 26: Normalisation 🧹

> **Phase 3: Advanced** · ⏱️ 60 minutes

## What you will learn

Why databases are split into many tables. You get a messy, wide **spreadsheet style** table (`raw_sales`) where every row repeats the customer's email, name and city and the product's category and price, with inconsistent spellings. You will clean it and split it into proper **normalised** tables.

This is daily work for data engineers, and the reason an ML team trusts the data.

## Concepts

| Normal form | Rule of thumb | Problem it removes |
|-------------|---------------|--------------------|
| 1NF | one value per cell, no repeating groups | `"Mouse, Keyboard"` in one cell |
| 2NF | every column depends on the **whole** key | product price stored on each order line |
| 3NF | no column depends on another non-key column | customer city stored on every order |

The three classic **anomalies** of a denormalised table:

* **Update anomaly**: a customer moves city; you must change 20 rows and might miss one.
* **Insert anomaly**: you cannot add a product until someone orders it.
* **Delete anomaly**: deleting the only order of a product also deletes the product's price.

### Target design

```
n_customers (customer_id PK, email UNIQUE, name, city)
n_products  (product_id PK, name UNIQUE, category, unit_price)
n_orders    (order_ref PK, customer_id → n_customers, order_date)
n_order_lines (order_ref → n_orders, product_id → n_products, quantity)  PK (order_ref, product_id)
```

> Data warehouses sometimes **denormalise on purpose** (star schemas, wide feature tables for ML) to make reading faster. Normalise for writing and integrity, denormalise for analytics.

## Your tasks (in `queries.sql`)

1. **`peek`**: (Not graded) Look at the raw data: SELECT * FROM raw_sales ORDER BY row_id;
2. **`create_tables`**: Create the 3NF tables (columns in this order): n_customers(customer_id INTEGER PK, email TEXT NOT NULL UNIQUE, name TEXT NOT NULL, city TEXT NOT NULL) n_products(product_id INTEGER PK, name TEXT NOT NULL UNIQUE, category TEXT NOT NULL, unit_price INTEGER NOT NULL) n_orders(order_ref TEXT PK, customer_id INTEGER NOT NULL FK to n_customers, order_date TEXT NOT NULL) n_order_lines(order_ref TEXT NOT NULL FK to n_orders, product_id INTEGER NOT NULL FK to n_products, quantity INTEGER NOT NULL CHECK > 0, primary key (order_ref, product_id))
3. **`clean_raw`**: Clean raw_sales in place with UPDATE: * customer_email: trimmed and lower case * product: trimmed * city: trimmed, and the variants standardised: 'HCM', 'HCMC', 'Ho Chi Minh City' (any case) -> 'Ho Chi Minh City'; 'HN', 'Hanoi', 'Ha Noi' (any case) -> 'Ha Noi'; everything else just trimmed.
4. **`load_customers`**: Fill n_customers with one row per distinct (cleaned) email, with its name and city. Use INSERT ... SELECT ... GROUP BY.
5. **`load_products`**: Fill n_products with one row per distinct product name, with its category and unit_price.
6. **`load_orders`**: Fill n_orders with one row per order_ref, looking up customer_id from n_customers by email.
7. **`load_order_lines`**: Fill n_order_lines with one row per (order_ref, product). Careful: some orders list the same product twice, so add up the quantities.
8. **`revenue_by_city`**: Using ONLY the n_ tables, show city and revenue (sum of quantity * unit_price). Order by revenue descending.

## How to check your work

```bash
python run.py 26 peek
cd "Day26 - Normalisation" && python -m pytest -v
```

<details>
<summary>💡 Hints</summary>

* Clean **before** loading: otherwise `' LAN.NGUYEN@gmail.com'` and `'lan.nguyen@gmail.com'` become two customers.
* Load parents before children: customers and products, then orders, then order lines (foreign keys!).
* `INSERT INTO t (cols) SELECT ... GROUP BY ...` gives exactly one row per group.

</details>

## Stretch goals ⭐

1. Move `category` into its own `n_categories` table. Which normal form does that fix?
2. Write a query on `raw_sales` and the same question on the `n_` tables. Which one is easier to keep correct?

## Self-check questions

* Explain the update anomaly with an example from `raw_sales`.
* Why does an ML feature table often look **denormalised** again?
