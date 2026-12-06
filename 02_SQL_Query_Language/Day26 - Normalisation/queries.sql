-- Day 26: Normalisation, from a messy spreadsheet to clean tables
-- setup.sql gives you raw_sales: one wide, repetitive table. Look at it first:
--     python run.py 26 peek
-- How to use this file:
--   * Each "-- name:" block is a SCRIPT; the tests run them IN ORDER and then check the new tables.
--   * Grade: python -m pytest -v   (from this folder)

-- name: peek
-- Task: (Not graded) Look at the raw data: SELECT * FROM raw_sales ORDER BY row_id;


-- name: create_tables
-- Task: Create the 3NF tables (columns in this order):
--   n_customers(customer_id INTEGER PK, email TEXT NOT NULL UNIQUE, name TEXT NOT NULL, city TEXT NOT NULL)
--   n_products(product_id INTEGER PK, name TEXT NOT NULL UNIQUE, category TEXT NOT NULL, unit_price INTEGER NOT NULL)
--   n_orders(order_ref TEXT PK, customer_id INTEGER NOT NULL FK to n_customers, order_date TEXT NOT NULL)
--   n_order_lines(order_ref TEXT NOT NULL FK to n_orders, product_id INTEGER NOT NULL FK to n_products,
--                 quantity INTEGER NOT NULL CHECK > 0, primary key (order_ref, product_id))


-- name: clean_raw
-- Task: Clean raw_sales in place with UPDATE:
--   * customer_email: trimmed and lower case
--   * product: trimmed
--   * city: trimmed, and the variants standardised: 'HCM', 'HCMC', 'Ho Chi Minh City' (any case) -> 'Ho Chi Minh City';
--     'HN', 'Hanoi', 'Ha Noi' (any case) -> 'Ha Noi'; everything else just trimmed.


-- name: load_customers
-- Task: Fill n_customers with one row per distinct (cleaned) email, with its name and city. Use INSERT ... SELECT ... GROUP BY.


-- name: load_products
-- Task: Fill n_products with one row per distinct product name, with its category and unit_price.


-- name: load_orders
-- Task: Fill n_orders with one row per order_ref, looking up customer_id from n_customers by email.


-- name: load_order_lines
-- Task: Fill n_order_lines with one row per (order_ref, product). Careful: some orders list the same product twice,
--   so add up the quantities.


-- name: revenue_by_city
-- Task: Using ONLY the n_ tables, show city and revenue (sum of quantity * unit_price). Order by revenue descending.

