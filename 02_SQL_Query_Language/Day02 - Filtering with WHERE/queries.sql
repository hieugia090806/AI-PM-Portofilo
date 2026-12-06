-- Day 02: Filtering with WHERE
-- How to use this file:
--   * Write ONE SQL statement under each "-- name:" block (replace the empty space).
--   * Do not rename or delete the "-- name:" lines: the tests look for them.
--   * Try a single query:   python run.py DAY NAME      (from the top folder)
--   * Grade the whole day:  python -m pytest -v          (from this folder)

-- name: q1_south_cities
-- Task: Show name of the cities in the 'South' region.


-- name: q2_expensive_products
-- Task: Show name and price of products costing more than 10,000,000 VND.


-- name: q3_cancelled_orders
-- Task: Show order_id, customer_id and order_date of every cancelled order (status 'cancelled').


-- name: q4_cheap_books
-- Task: Show name and price of products in category 10 or 11 (books) that cost less than 200,000 VND. Use IN.


-- name: q5_june_online_orders
-- Task: Show order_id, order_date and channel of orders placed in June 2026 (2026-06-01 to 2026-06-30)
--   through the 'web' or 'app' channel. Use BETWEEN for the dates.


-- name: q6_open_orders
-- Task: Show order_id and status of orders that are neither 'delivered' nor 'cancelled'. Use NOT IN.


-- name: q7_mid_salaries
-- Task: Show full_name and salary of employees earning between 15,000,000 and 40,000,000 VND (inclusive).


-- name: q8_out_of_stock_active
-- Task: Show product_id and name of products that are active (is_active = 1) but have stock = 0.

