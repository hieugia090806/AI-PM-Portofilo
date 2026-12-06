-- Day 12: LEFT JOIN and finding what is missing
-- How to use this file:
--   * Write ONE SQL statement under each "-- name:" block (replace the empty space).
--   * Do not rename or delete the "-- name:" lines: the tests look for them.
--   * Try a single query:   python run.py DAY NAME      (from the top folder)
--   * Grade the whole day:  python -m pytest -v          (from this folder)

-- name: q1_orders_per_customer
-- Task: Show customer_id, first_name and orders (number of orders, 0 for customers who never ordered)
--   for EVERY customer. Order by customer_id.


-- name: q2_customers_without_orders
-- Task: Show customer_id, first_name, last_name and signup_date of customers who never placed an order
--   (LEFT JOIN + IS NULL, the "anti-join"). Order by customer_id.


-- name: q3_never_sold_products
-- Task: Show product_id and name of products that never appear in order_items. Order by product_id.


-- name: q4_products_without_reviews
-- Task: Show the name of products that have no review. Order by name.


-- name: q5_orders_without_payment
-- Task: Show order_id and status of orders that have no payment. Order by order_id.


-- name: q6_products_per_category
-- Task: Show category (name) and products (count) for EVERY category, including those with 0 products.
--   Order by products descending, then category.


-- name: q7_store_orders_per_employee
-- Task: Show full_name and store_orders (orders they handled, 0 if none) for every employee.
--   Order by store_orders descending, then full_name.


-- name: q8_orders_2026_per_customer
-- Task: Show customer_id and orders_2026 (orders placed in 2026, 0 if none) for EVERY customer.
--   Careful: the date condition belongs in the ON clause, not in WHERE. Order by customer_id.

