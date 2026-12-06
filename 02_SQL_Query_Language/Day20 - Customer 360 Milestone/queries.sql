-- Day 20: Customer 360 report (Phase 2 milestone)
-- Definitions used in every task:
--   * a "valid order" is an order whose status is not 'cancelled'
--   * "spent" / "revenue" = sum of payments.amount
--   * item revenue = quantity * unit_price * (1 - discount)
-- How to use this file:
--   * Write ONE SQL statement under each "-- name:" block (CTEs with WITH count as one statement).
--   * Do not rename or delete the "-- name:" lines: the tests look for them.
--   * Try a single query:   python run.py DAY NAME      (from the top folder)
--   * Grade the whole day:  python -m pytest -v          (from this folder)

-- name: q1_customer_360
-- Task: One row per customer (ALL 60): customer_id, full_name, city, valid_orders, total_spent (0 if none),
--   avg_rating_given (2 decimals, NULL if no reviews) and last_order_date (latest valid order, NULL if none).
--   Order by total_spent descending, then customer_id.


-- name: q2_city_leaderboard
-- Task: Per city: city, customers (all customers), buyers (customers with a payment), revenue (0 if none) and
--   revenue_per_customer (revenue / customers, 0 decimals). Order by revenue descending.


-- name: q3_product_scorecard
-- Task: Top 10 active products by item revenue from valid orders: product (name), category (name), units,
--   revenue (0 decimals), avg_rating (2 decimals, NULL if no reviews) and reviews (count, 0 if none).
--   Order by revenue descending, then product.


-- name: q4_sales_rep_performance
-- Task: For every 'Sales Rep': sales_rep (full_name), manager (manager's full_name), store_orders (valid store
--   orders, 0 if none) and revenue (payments of their orders, 0 if none). Order by revenue descending, then sales_rep.


-- name: q5_repeat_rate
-- Task: One row: buyers (customers with at least 1 valid order), repeat_buyers (at least 2 valid orders)
--   and repeat_rate_pct (1 decimal).


-- name: q6_dormant_vips
-- Task: VIPs at risk: customers who spent at least 20,000,000 in total but whose latest valid order is before
--   2026-03-01. Show customer_id, full_name, total_spent and last_order_date. Order by total_spent descending.

