-- Day 22: Window functions II (running totals, LAG/LEAD, moving averages)
-- Monthly revenue = sum of payments.amount grouped by strftime('%Y-%m', paid_at).
-- How to use this file:
--   * Write ONE SQL statement under each "-- name:" block (CTEs with WITH count as one statement).
--   * Do not rename or delete the "-- name:" lines: the tests look for them.
--   * Try a single query:   python run.py DAY NAME      (from the top folder)
--   * Grade the whole day:  python -m pytest -v          (from this folder)

-- name: q1_running_revenue
-- Task: month, revenue and cumulative_revenue (running total from the first month). Order by month.


-- name: q2_month_over_month
-- Task: month, revenue, prev_revenue (LAG) and growth_pct ((revenue - prev) * 100.0 / prev, 1 decimal,
--   NULL for the first month). Order by month.


-- name: q3_moving_average
-- Task: month, revenue and moving_avg_3m: the average of this month and the 2 previous months
--   (ROWS BETWEEN 2 PRECEDING AND CURRENT ROW), 0 decimals. Order by month.


-- name: q4_days_between_orders
-- Task: For customers 1 to 5: customer_id, order_id, order_date and days_since_prev (whole days since the
--   customer's previous order, NULL for the first). Order by customer_id, order_date, order_id.


-- name: q5_customer_running_spend
-- Task: For customer 11: payment_id, paid_at, amount and running_total (cumulative by paid_at, then payment_id).
--   Order by paid_at, payment_id.


-- name: q6_price_vs_category
-- Task: For every product: name, category_id, price, category_avg (average price in its category, 0 decimals)
--   and diff_from_avg (price - category_avg, 0 decimals). Order by category_id, price descending, name.


-- name: q7_next_order_gap
-- Task: For orders of customer 11: order_id, order_date, next_order_date (LEAD) and is_last
--   (1 if there is no next order, else 0). Order by order_date, order_id.

