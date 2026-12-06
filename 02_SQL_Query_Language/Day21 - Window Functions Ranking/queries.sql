-- Day 21: Window functions I (ranking)
-- How to use this file:
--   * Write ONE SQL statement under each "-- name:" block (CTEs with WITH count as one statement).
--   * Do not rename or delete the "-- name:" lines: the tests look for them.
--   * Try a single query:   python run.py DAY NAME      (from the top folder)
--   * Grade the whole day:  python -m pytest -v          (from this folder)

-- name: q1_order_sequence
-- Task: For customers 1 to 5 show customer_id, order_id, order_date and order_seq (1 for the customer's first
--   order, 2 for the second... by order_date then order_id). Order by customer_id, order_seq.


-- name: q2_rank_vs_dense_rank
-- Task: For products in category 11 and 12 show name, category_id, price, price_rank (RANK by price descending
--   within the category) and dense_price_rank (DENSE_RANK, same window). Order by category_id, price_rank, name.


-- name: q3_top2_per_category
-- Task: The 2 most expensive products of each category: category_id, name, price and rn (1 or 2, by price
--   descending, ties by product_id). Order by category_id, rn.


-- name: q4_first_order
-- Task: Each customer's FIRST order: customer_id, order_id, order_date (earliest date, ties by order_id),
--   using ROW_NUMBER. Order by customer_id.


-- name: q5_top3_customers_per_city
-- Task: Top 3 spenders of each city: city (name), customer_id, total_spent and city_rank (RANK by total_spent
--   descending). Order by city, city_rank, customer_id.


-- name: q6_spend_quartiles
-- Task: Split buyers into 4 groups by total_spent with NTILE(4) (1 = top spenders; order the window by total_spent
--   descending, then customer_id). Show customer_id, total_spent, spend_quartile. Order by total_spent descending, customer_id.


-- name: q7_payment_method_share
-- Task: Without a CTE or subquery for the total: method, revenue and share_pct = revenue as a % of ALL revenue
--   (1 decimal), using SUM(...) OVER (). Order by revenue descending.

