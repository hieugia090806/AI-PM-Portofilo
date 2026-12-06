-- Day 13: Joining many tables
-- Revenue of an order line = quantity * unit_price * (1 - discount)
-- How to use this file:
--   * Write ONE SQL statement under each "-- name:" block (replace the empty space).
--   * Do not rename or delete the "-- name:" lines: the tests look for them.
--   * Try a single query:   python run.py DAY NAME      (from the top folder)
--   * Grade the whole day:  python -m pytest -v          (from this folder)

-- name: q1_order_details
-- Task: For orders 1 to 3 show order_id, customer (first_name || ' ' || last_name), product (name),
--   category (name) and quantity. Order by order_id, product.


-- name: q2_revenue_by_category
-- Task: For orders that are not cancelled or returned, show category (name) and revenue (rounded to 0 decimals).
--   Order by revenue descending.


-- name: q3_revenue_by_parent_category
-- Task: Same revenue rule as q2, but grouped by the PARENT category (Electronics, Home, Books, Fashion).
--   Join categories twice: once for the product's category, once for its parent. Show parent_category and revenue.
--   Note: 'Gaming Accessories' sits under 'Accessories'; for this task use the direct parent only.
--   Order by revenue descending.


-- name: q4_revenue_by_region
-- Task: Show region and revenue (sum of payments.amount) using payments -> orders -> customers -> cities.
--   Order by revenue descending.


-- name: q5_top_customers
-- Task: Show customer_id, customer (full name), city and total_spent (sum of payments.amount) for the
--   top 5 customers by total_spent.


-- name: q6_sales_rep_revenue
-- Task: For every employee who handled store orders show sales_rep (full_name), office (city name of the
--   employee), orders (number of paid store orders) and revenue (sum of payments.amount). Order by revenue descending.


-- name: q7_rating_by_category
-- Task: Show category (name), avg_rating (2 decimals) and reviews (count) for categories with at least 5 reviews.
--   Order by avg_rating descending, then category.

