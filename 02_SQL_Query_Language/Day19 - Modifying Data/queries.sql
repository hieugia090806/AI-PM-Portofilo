-- Day 19: Modifying data (INSERT, UPDATE, DELETE, UPSERT)
-- The empty loyalty tables from Day 18 already exist (see setup.sql).
-- How to use this file:
--   * Each "-- name:" block is a SCRIPT (one or more statements ending with ;).
--   * The tests run the blocks IN ORDER on a fresh database, checking the data after each one.
--   * See the current state any time:  python run.py 19      (runs every block, prints the last statement)
--   * Grade: python -m pytest -v   (from this folder)

-- name: insert_tiers
-- Task: Insert 4 tiers (tier_id, name, min_points, discount_pct):
--   (1, 'Bronze', 0, 0), (2, 'Silver', 1000, 5), (3, 'Gold', 5000, 10), (4, 'Diamond', 20000, 15).


-- name: enrol_buyers
-- Task: Enrol every customer who has at least one payment, in tier 1, with points = their total payments / 10000
--   (integer division). Use INSERT INTO ... SELECT.


-- name: review_bonus
-- Task: Give 500 bonus points to every member who has written at least one review.


-- name: assign_tiers
-- Task: Set each member's tier_id to the highest tier whose min_points is <= the member's points.
--   Use a correlated subquery inside UPDATE ... SET.


-- name: remove_lapsed
-- Task: Delete members who have NO order in 2026 that was not cancelled.


-- name: upsert_points
-- Task: Customer 7 (not a member) and customer 26 each earn 300 points. In ONE INSERT statement, insert them
--   into tier 1 with 300 points, or, if they are already members, ADD 300 to their points.
--   Use INSERT ... ON CONFLICT (customer_id) DO UPDATE SET points = points + excluded.points.


-- name: book_price_increase
-- Task: Tech books (category_id 10) get 5% more expensive. Update their price to price * 1.05 rounded to
--   the nearest 1,000 VND, stored as an INTEGER.

