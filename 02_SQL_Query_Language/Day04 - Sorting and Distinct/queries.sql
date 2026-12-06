-- Day 04: Sorting and DISTINCT
-- How to use this file:
--   * Write ONE SQL statement under each "-- name:" block (replace the empty space).
--   * Do not rename or delete the "-- name:" lines: the tests look for them.
--   * Try a single query:   python run.py DAY NAME      (from the top folder)
--   * Grade the whole day:  python -m pytest -v          (from this folder)

-- name: q1_price_high_to_low
-- Task: Show name and price of all products, most expensive first.
--   For equal prices, sort by name A to Z.


-- name: q2_top3_expensive
-- Task: Show name and price of the 3 most expensive products.


-- name: q3_customer_directory
-- Task: Show last_name and first_name of every customer, sorted by last_name then first_name (A to Z).


-- name: q4_order_statuses
-- Task: Show each different order status once, as the column status, sorted A to Z.


-- name: q5_customer_cities
-- Task: Show each different city_id that appears in customers, sorted ascending.


-- name: q6_products_page_2
-- Task: Pagination: products are shown 10 per page, ordered by product_id.
--   Show product_id and name for page 2 (rows 11 to 20). Use LIMIT and OFFSET.


-- name: q7_newest_customers
-- Task: Show customer_id and signup_date of the 5 most recent signups (ties: smaller customer_id first).


-- name: q8_birth_year_nulls_last
-- Task: Show customer_id and birth_year of all customers, oldest first (smallest birth_year),
--   with unknown birth years (NULL) at the END. Ties: customer_id ascending.

