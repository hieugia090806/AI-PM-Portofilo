-- Day 16: UNION, INTERSECT, EXCEPT
-- How to use this file:
--   * Write ONE SQL statement under each "-- name:" block (replace the empty space).
--   * Do not rename or delete the "-- name:" lines: the tests look for them.
--   * Try a single query:   python run.py DAY NAME      (from the top folder)
--   * Grade the whole day:  python -m pytest -v          (from this folder)

-- name: q1_people_directory
-- Task: One list of everyone: customers (first_name || ' ' || last_name) and employees (full_name).
--   Columns: name and type ('customer' or 'employee'). Keep duplicates. Order by type, name.


-- name: q2_active_cities
-- Task: Show city_id of every city that has customers OR employees (each city once). Order by city_id.


-- name: q3_reviewed_and_sold_in_june
-- Task: Show product_id of products that were reviewed at least once AND appear in an order placed in June 2026.
--   Use INTERSECT. Order by product_id.


-- name: q4_buyers_without_reviews
-- Task: Show customer_id of customers who placed an order but never wrote a review. Use EXCEPT.
--   Order by customer_id.


-- name: q5_union_vs_union_all
-- Task: One row with union_all_rows (number of rows of: customer_id from orders UNION ALL customer_id from reviews)
--   and union_rows (same but with UNION).


-- name: q6_activity_feed
-- Task: The 10 latest activities: orders (day = order_date, kind = 'order') and reviews (day = created_at,
--   kind = 'review'), with customer_id. Columns: day, kind, customer_id.
--   Order by day descending, then kind, then customer_id.

