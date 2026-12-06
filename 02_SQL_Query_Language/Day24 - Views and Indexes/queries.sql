-- Day 24: Views and indexes
-- How to use this file:
--   * Each "-- name:" block is a SCRIPT (one or more statements ending with ;).
--   * The tests run ALL blocks in order on a fresh database, then inspect views, indexes and query plans.
--   * Grade: python -m pytest -v   (from this folder)

-- name: view_customer_spend
-- Task: Create a view v_customer_spend with columns customer_id, payments (count) and total_spent
--   (sum of payments.amount), one row per customer who has at least one payment.


-- name: view_monthly_kpis
-- Task: Create a view v_monthly_kpis with columns month ('YYYY-MM' of order_date), orders (all orders),
--   cancelled (cancelled orders) and cancel_rate_pct (1 decimal). One row per month.


-- name: index_orders_customer_date
-- Task: Create an index idx_orders_customer_date on orders(customer_id, order_date).


-- name: index_payments_order
-- Task: Create an index idx_payments_order on payments(order_id) (foreign keys are not indexed automatically!).


-- name: index_open_orders
-- Task: Create a PARTIAL index idx_orders_open on orders(order_date) that only contains orders whose status is
--   'pending' or 'shipped'.


-- name: unique_index_product_name
-- Task: Make product names unique with a UNIQUE index idx_products_name on products(name).

