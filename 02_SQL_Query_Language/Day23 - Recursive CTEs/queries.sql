-- Day 23: Recursive CTEs
-- How to use this file:
--   * Write ONE SQL statement under each "-- name:" block (CTEs with WITH count as one statement).
--   * Do not rename or delete the "-- name:" lines: the tests look for them.
--   * Try a single query:   python run.py DAY NAME      (from the top folder)
--   * Grade the whole day:  python -m pytest -v          (from this folder)

-- name: q1_numbers
-- Task: Generate the numbers 1 to 10 in a column x with a recursive CTE. Order by x.


-- name: q2_june_calendar
-- Task: Every date of June 2026 ('2026-06-01' to '2026-06-30') in a column day. Order by day.


-- name: q3_daily_orders_with_zeros
-- Task: day and orders (number of orders that day, 0 when none) for EVERY day of June 2026. Order by day.


-- name: q4_org_chart
-- Task: The company hierarchy: employee_id, full_name, level (CEO = 1) and path, the chain of names from the CEO
--   separated by ' > ' (e.g. 'Tran Quoc Bao > Le Thu Ha'). Order by path.


-- name: q5_sales_organisation
-- Task: Everyone who works under the Head of Sales (employee 2) at ANY depth (not including employee 2):
--   employee_id, full_name, title. Order by employee_id.


-- name: q6_category_paths
-- Task: category_id, depth (top level = 1) and path (e.g. 'Electronics > Accessories > Gaming Accessories')
--   for every category. Order by path.


-- name: q7_revenue_by_root_category
-- Task: Item revenue (quantity * unit_price * (1 - discount), orders not cancelled) rolled up to the ROOT
--   category (Electronics, Home, Books, Fashion), correctly handling deeper levels like Gaming Accessories.
--   Columns: root_category and revenue (0 decimals). Order by revenue descending.

