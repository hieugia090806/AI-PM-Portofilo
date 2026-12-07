-- Day 01: First Queries
-- How to use this file:
--   * Write ONE SQL statement under each "-- name:" block (replace the empty space).
--   * Do not rename or delete the "-- name:" lines: the tests look for them.
--   * Try a single query:   python run.py DAY NAME      (from the top folder)
--   * Grade the whole day:  python -m pytest -v          (from this folder)

-- name: q1_all_cities
-- Task: Show every column of every row in the cities table.
SELECT city_id, name, region FROM cities;

-- name: q2_product_prices
-- Task: Show the name and price of every product.
SELECT name, price FROM products;

-- name: q3_customer_contacts
-- Task: Show first_name, last_name and email of every customer.
SELECT first_name, last_name, email FROM customers;

-- name: q4_aliases
-- Task: Show product names and prices, renamed to the columns product and price_vnd.
SELECT name AS product, price AS price_vnd FROM products;

-- name: q5_price_in_usd
-- Task: Show each product's name, price, and its price in US dollars as price_usd (1 USD = 25,000 VND).
--   Divide by 25000.0 (with .0!) to get decimals.
SELECT name, price, price / 25000.0 AS price_usd FROM products;

-- name: q6_first_five_employees
-- Task: Show the full_name and title of 5 employees using LIMIT.
SELECT full_name, title FROM employees LIMIT 5;
