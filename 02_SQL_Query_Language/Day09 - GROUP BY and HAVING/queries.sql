-- Day 09: GROUP BY and HAVING
-- How to use this file:
--   * Write ONE SQL statement under each "-- name:" block (replace the empty space).
--   * Do not rename or delete the "-- name:" lines: the tests look for them.
--   * Try a single query:   python run.py DAY NAME      (from the top folder)
--   * Grade the whole day:  python -m pytest -v          (from this folder)

-- name: q1_orders_by_status
-- Task: Show status and orders (number of orders) per status. Order by orders descending, then status.


-- name: q2_customers_per_city
-- Task: Show city_id and customers (count) per city. Order by customers descending, then city_id.


-- name: q3_category_price_range
-- Task: Per category_id show products (count), min_price and max_price. Order by category_id.


-- name: q4_revenue_by_method
-- Task: Per payment method show method, payments (count) and revenue (sum of amount). Order by revenue descending.


-- name: q5_monthly_orders
-- Task: Show month ('YYYY-MM') and orders (count) for every month. Order by month.


-- name: q6_loyal_customers
-- Task: Show customer_id and orders for customers with at least 10 orders (any status).
--   Order by orders descending, then customer_id.


-- name: q7_popular_products
-- Task: Show product_id and units (total quantity sold, from order_items) for products with at least 30 units.
--   Order by units descending, then product_id.


-- name: q8_channel_status_matrix
-- Task: Show channel, status and orders for every channel and status combination that exists.
--   Order by channel, then status.

