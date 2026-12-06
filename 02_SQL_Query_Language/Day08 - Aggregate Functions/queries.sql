-- Day 08: Aggregate Functions
-- Each query here returns exactly ONE row.
-- How to use this file:
--   * Write ONE SQL statement under each "-- name:" block (replace the empty space).
--   * Do not rename or delete the "-- name:" lines: the tests look for them.
--   * Try a single query:   python run.py DAY NAME      (from the top folder)
--   * Grade the whole day:  python -m pytest -v          (from this folder)

-- name: q1_customer_counts
-- Task: Show total_customers, with_email (customers having an email) and with_phone.


-- name: q2_price_stats
-- Task: Show min_price, max_price and avg_price (rounded to 0 decimals) of all products.


-- name: q3_total_revenue
-- Task: Show total_revenue (sum of all payment amounts) and payment_count.


-- name: q4_distinct_buyers
-- Task: Show buyers: how many different customers have placed at least one order.


-- name: q5_delivered_2025
-- Task: Show delivered_2025: the number of delivered orders placed in 2025.


-- name: q6_review_summary
-- Task: Show avg_rating (2 decimals), review_count and five_star (number of 5 star reviews).
--   Tip: SUM(rating = 5) counts the true conditions.


-- name: q7_sales_volume
-- Task: From order_items show units_sold (total quantity) and gross_sales
--   (sum of quantity * unit_price * (1 - discount), rounded to 0 decimals).


-- name: q8_sales_rep_salaries
-- Task: For employees with title 'Sales Rep' show reps, avg_salary (0 decimals) and salary_range (max - min).

