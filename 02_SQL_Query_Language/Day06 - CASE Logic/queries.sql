-- Day 06: CASE Logic
-- How to use this file:
--   * Write ONE SQL statement under each "-- name:" block (replace the empty space).
--   * Do not rename or delete the "-- name:" lines: the tests look for them.
--   * Try a single query:   python run.py DAY NAME      (from the top folder)
--   * Grade the whole day:  python -m pytest -v          (from this folder)

-- name: q1_price_band
-- Task: Show name, price and price_band: 'budget' (under 1,000,000), 'mid-range' (under 10,000,000)
--   or 'premium'. Order by product_id.


-- name: q2_age_group
-- Task: Show customer_id, birth_year and age_group. Age = 2026 - birth_year.
--   'unknown' if birth_year is NULL, 'under 25', '25-39', otherwise '40+'. Order by customer_id.


-- name: q3_stock_status
-- Task: Show name, stock and stock_status: 'discontinued' if is_active = 0, else 'out of stock' if stock = 0,
--   else 'low' if stock < 10, else 'ok'. Order by product_id.


-- name: q4_shipping_label
-- Task: For orders 1 to 10 show order_id, shipping_fee and shipping: 'free' when the fee is 0, else 'paid'.
--   Use IIF. Order by order_id.


-- name: q5_rating_label
-- Task: Show review_id, rating and label for reviews of product 2, using the "simple CASE" form
--   (CASE rating WHEN 5 THEN ...): 5 'excellent', 4 'good', 3 'average', anything else 'poor'. Order by review_id.


-- name: q6_custom_status_order
-- Task: Show order_id and status of orders from June 2026 sorted in business order:
--   pending, shipped, delivered, returned, cancelled; ties by order_id. Use CASE inside ORDER BY.


-- name: q7_student_flag
-- Task: Show customer_id and is_student: 1 if the email ends with '@swin.edu.au', otherwise 0
--   (including customers without email). Order by customer_id.

