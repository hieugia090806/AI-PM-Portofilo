-- Day 10: Sales Dashboard (Phase 1 milestone)
-- Only single table queries: everything from Days 01 to 09.
-- How to use this file:
--   * Write ONE SQL statement under each "-- name:" block (replace the empty space).
--   * Do not rename or delete the "-- name:" lines: the tests look for them.
--   * Try a single query:   python run.py DAY NAME      (from the top folder)
--   * Grade the whole day:  python -m pytest -v          (from this folder)

-- name: q1_order_kpis
-- Task: One row with total_orders, unique_customers and cancel_rate_pct
--   (percentage of orders with status 'cancelled', rounded to 1 decimal).


-- name: q2_monthly_revenue_2026
-- Task: For payments made in 2026, show month ('YYYY-MM' of paid_at), revenue (sum of amount) and
--   avg_payment (rounded to 0 decimals). Order by month.


-- name: q3_channel_mix
-- Task: Per channel show orders and share_pct (orders of that channel as a percentage of all orders, 1 decimal).
--   Use (SELECT COUNT(*) FROM orders) for the total. Order by orders descending.


-- name: q4_top5_products_by_revenue
-- Task: From order_items show product_id, units (total quantity) and revenue
--   (sum of quantity * unit_price * (1 - discount), rounded to 0 decimals) for the top 5 products by revenue.


-- name: q5_rating_distribution
-- Task: Show rating, reviews (count) and pct (share of all reviews, 1 decimal) for each rating. Order by rating descending.


-- name: q6_quarterly_orders
-- Task: For orders that were not cancelled show year (INTEGER), quarter (1-4, INTEGER) and orders.
--   Quarter = (month + 2) / 3 with integer division. Order by year, quarter.


-- name: q7_price_band_summary
-- Task: Group products into price_band ('budget' under 1,000,000, 'mid-range' under 10,000,000, else 'premium')
--   and show price_band, products (count) and avg_price (0 decimals). Order by avg_price.

