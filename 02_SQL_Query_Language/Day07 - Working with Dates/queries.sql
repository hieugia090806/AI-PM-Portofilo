-- Day 07: Working with Dates
-- The dataset's "today" is 2026-06-30. Use that literal date, never date('now') (results would change every day).
-- How to use this file:
--   * Write ONE SQL statement under each "-- name:" block (replace the empty space).
--   * Do not rename or delete the "-- name:" lines: the tests look for them.
--   * Try a single query:   python run.py DAY NAME      (from the top folder)
--   * Grade the whole day:  python -m pytest -v          (from this folder)

-- name: q1_order_month
-- Task: For orders 1 to 10 show order_id, order_date and order_month in the format 'YYYY-MM'. Order by order_id.


-- name: q2_signed_up_2025
-- Task: Show customer_id and signup_date of customers who signed up in 2025. Order by signup_date, then customer_id.


-- name: q3_days_since_signup
-- Task: Show customer_id and days_since_signup (whole days from signup_date to 2026-06-30) for the 10 oldest
--   accounts. Order by days_since_signup descending, then customer_id.


-- name: q4_weekend_orders
-- Task: Show order_id and order_date of orders from May 2026 that were placed on a Saturday or Sunday.
--   strftime('%w', ...) gives '0' for Sunday ... '6' for Saturday. Order by order_id.


-- name: q5_expected_delivery
-- Task: Show order_id, order_date and expected_delivery (7 days after the order date) for 'shipped' orders.
--   Order by order_id.


-- name: q6_payment_hour
-- Task: Show payment_id, paid_at and pay_hour (the hour 0-23 as an INTEGER) for payments 1 to 10.
--   Order by payment_id.


-- name: q7_years_of_service
-- Task: Show full_name, hire_date and years_of_service (whole years until 2026-06-30, use 365.25 days per year
--   and CAST to INTEGER). Order by years_of_service descending, then full_name.


-- name: q8_last_30_days
-- Task: Show order_id and order_date of orders in the last 30 days, i.e. on or after date('2026-06-30', '-30 days').
--   Order by order_date, then order_id.

