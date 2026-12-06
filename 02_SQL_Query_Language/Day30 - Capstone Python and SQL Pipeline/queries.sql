-- Day 30: SQL used by pipeline.py (table: marketplace_orders, see SCHEMA in pipeline.py)
-- "Revenue" = quantity * unit_price of 'completed' orders only.
-- These queries run on the data YOUR load_csv() loaded, so finish the Python part first.

-- name: kpis
-- Task: One row: orders (all loaded orders), completed_orders, revenue, buyers (distinct buyer_email among completed
--   orders) and avg_order_value (revenue / completed_orders, 0 decimals).


-- name: revenue_by_province
-- Task: province, orders (completed) and revenue. Order by revenue descending.


-- name: top_products
-- Task: product_name, units and revenue of the 5 best products by revenue (completed orders). Ties: product_name.


-- name: problem_rate_by_province
-- Task: province, orders (all), problem_orders (cancelled or returned) and problem_rate_pct (1 decimal).
--   Order by problem_rate_pct descending, then province.


-- name: daily_revenue
-- Task: order_date and revenue (completed orders) for every day that has completed orders. Order by order_date.

