-- Day 11: INNER JOIN
-- How to use this file:
--   * Write ONE SQL statement under each "-- name:" block (replace the empty space).
--   * Do not rename or delete the "-- name:" lines: the tests look for them.
--   * Try a single query:   python run.py DAY NAME      (from the top folder)
--   * Grade the whole day:  python -m pytest -v          (from this folder)

-- name: q1_orders_with_customer
-- Task: For orders 1 to 10 show order_id, order_date, first_name and last_name of the customer. Order by order_id.


-- name: q2_products_with_category
-- Task: Show product (product name) and category (category name) for every product.
--   Order by category, then product.


-- name: q3_central_customers
-- Task: Show first_name, last_name, city (city name) for customers living in the 'Central' region.
--   Order by city, last_name, first_name.


-- name: q4_order_lines
-- Task: For orders 1 to 3 show order_id, product (name), quantity and unit_price. Order by order_id, product.


-- name: q5_store_orders_with_rep
-- Task: For store orders placed in June 2026 show order_id, order_date and sales_rep (employee full_name).
--   Order by order_id.


-- name: q6_revenue_by_channel
-- Task: Join payments to orders and show channel, payments (count) and revenue (sum of amount).
--   Order by revenue descending.


-- name: q7_one_star_reviews
-- Task: Show product (name), rating, comment and created_at of every 1 star review.
--   Order by created_at, then product.

