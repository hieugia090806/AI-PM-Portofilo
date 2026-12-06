-- Day 15: Subqueries
-- How to use this file:
--   * Write ONE SQL statement under each "-- name:" block (replace the empty space).
--   * Do not rename or delete the "-- name:" lines: the tests look for them.
--   * Try a single query:   python run.py DAY NAME      (from the top folder)
--   * Grade the whole day:  python -m pytest -v          (from this folder)

-- name: q1_above_average_price
-- Task: Show name and price of products priced above the average product price. Order by price descending.


-- name: q2_laptop_buyers
-- Task: Show customer_id and first_name of customers who bought at least one product in category 6 (Laptops).
--   Use WHERE customer_id IN (subquery). Order by customer_id.


-- name: q3_latest_order_per_customer
-- Task: Show customer_id, order_id and order_date of each customer's most recent order, using a CORRELATED
--   subquery (MAX(order_date) for the same customer). Order by customer_id, order_id.


-- name: q4_reviewers
-- Task: Show customer_id and first_name of customers who wrote at least one review. Use EXISTS.
--   Order by customer_id.


-- name: q5_lapsed_customers
-- Task: Show customer_id of customers who ordered in 2025 but have NO order in 2026. Use NOT EXISTS.
--   Order by customer_id.


-- name: q6_review_counts
-- Task: Show name and review_count (a correlated subquery inside SELECT) for the 10 most reviewed products.
--   Ties: name A to Z.


-- name: q7_average_customer_spend
-- Task: One row with avg_customer_spend: the average of per-customer totals (sum of payments.amount per customer),
--   rounded to 0 decimals. Use a subquery in FROM (a derived table).


-- name: q8_priciest_in_category
-- Task: Show category_id, name and price of the most expensive product in each category (correlated subquery).
--   Order by category_id.

