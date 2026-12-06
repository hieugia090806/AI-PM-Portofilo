-- Day 17: Common Table Expressions (WITH)
-- "Revenue" in this file = sum of payments.amount.
-- How to use this file:
--   * Write ONE SQL statement under each "-- name:" block (replace the empty space).
--   * Do not rename or delete the "-- name:" lines: the tests look for them.
--   * Try a single query:   python run.py DAY NAME      (from the top folder)
--   * Grade the whole day:  python -m pytest -v          (from this folder)

-- name: q1_above_average_spenders
-- Task: With a CTE named customer_totals (customer_id, total_spent), show customers whose total_spent is above
--   the average total_spent. Columns: customer_id, total_spent. Order by total_spent descending.


-- name: q2_month_over_month
-- Task: With a CTE monthly (month 'YYYY-MM' of paid_at, revenue), show month, revenue and prev_revenue (the
--   previous month's revenue, NULL for the first month) by joining the CTE to itself.
--   Tip: the previous month of m is strftime('%Y-%m', date(m || '-01', '-1 month')). Order by month.


-- name: q3_category_share
-- Task: Using two CTEs (category_revenue and total), show category (name), revenue (sum of line totals for
--   orders not cancelled/returned, 0 decimals) and share_pct (1 decimal). Order by revenue descending.


-- name: q4_spend_segments
-- Task: Segment EVERY customer by total_spent (0 if no payments): 'high' (>= 50,000,000), 'medium' (>= 10,000,000),
--   'low' (> 0), 'none'. Show segment, customers (count) and avg_spent (0 decimals). Order by avg_spent descending.


-- name: q5_best_month_per_year
-- Task: With a CTE of monthly revenue (year, month, revenue), show for each year the month with the highest revenue.
--   Columns: year, month, revenue. Order by year.


-- name: q6_city_report
-- Task: With CTEs, build one row per city: city, customers (all customers living there), buyers (customers
--   with at least one payment) and revenue (0 if none). Order by revenue descending, then city.

