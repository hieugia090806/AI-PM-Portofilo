-- Day 14: Self joins and cross joins
-- How to use this file:
--   * Write ONE SQL statement under each "-- name:" block (replace the empty space).
--   * Do not rename or delete the "-- name:" lines: the tests look for them.
--   * Try a single query:   python run.py DAY NAME      (from the top folder)
--   * Grade the whole day:  python -m pytest -v          (from this folder)

-- name: q1_employee_manager
-- Task: Show employee (full_name) and manager (their manager's full_name, NULL for the CEO) for every employee.
--   Order by the employee's employee_id.


-- name: q2_team_sizes
-- Task: Show manager (full_name) and direct_reports (count) for every employee who manages someone.
--   Order by direct_reports descending, then manager.


-- name: q3_salary_gap
-- Task: Show employee, manager and salary_gap (manager salary - employee salary) for the 5 biggest gaps.
--   Ties: employee A to Z.


-- name: q4_similar_products
-- Task: Find pairs of products in the same category whose prices differ by at most 300,000 VND.
--   Show product_a, product_b (each pair once: a.product_id < b.product_id) and price_diff (absolute).
--   Order by product_a, product_b.


-- name: q5_category_tree
-- Task: Show category and parent (parent category name, NULL for top level) for every category.
--   Order by category_id.


-- name: q6_city_channel_grid
-- Task: Build every combination of city name and sales channel ('web', 'app', 'store') with CROSS JOIN.
--   Use (SELECT DISTINCT channel FROM orders) as the second table. Show city and channel. Order by city, channel.


-- name: q7_city_channel_orders
-- Task: Using the grid from q6, show city, channel and orders (number of orders by customers of that city through
--   that channel, 0 if none). Order by city, channel.

