-- Day 18: Creating tables (DDL)
-- VinaShop is launching a loyalty programme. Design its tables.
-- How to use this file:
--   * Each "-- name:" block is a SCRIPT: it may contain one or more statements, each ending with ;
--   * Do not rename or delete the "-- name:" lines: the tests look for them.
--   * The tests run your blocks in order on a fresh copy of the database and then inspect the result.
--   * Grade: python -m pytest -v   (from this folder)

-- name: create_loyalty_tiers
-- Task: Create table loyalty_tiers with columns:
--   tier_id INTEGER primary key; name TEXT required and unique;
--   min_points INTEGER required, must be >= 0;
--   discount_pct REAL required, default 0, must be between 0 and 30.


-- name: create_loyalty_members
-- Task: Create table loyalty_members with columns:
--   member_id INTEGER primary key; customer_id INTEGER required, unique, foreign key to customers;
--   tier_id INTEGER required, foreign key to loyalty_tiers; points INTEGER required, default 0, must be >= 0;
--   joined_on TEXT required, default '2026-06-30'.


-- name: create_member_badges
-- Task: Create table member_badges with member_id (INTEGER, required, foreign key to loyalty_members),
--   badge (TEXT, required) and earned_on (TEXT, optional). The primary key is the PAIR (member_id, badge).


-- name: add_referral_code
-- Task: Add an optional TEXT column referral_code to loyalty_members (ALTER TABLE).


-- name: create_vip_snapshot
-- Task: Create table vip_customers FROM A QUERY (CREATE TABLE ... AS SELECT) with columns customer_id and
--   total_spent (sum of payments.amount), only for customers who spent at least 50,000,000 VND.


-- name: drop_badges_safely
-- Task: Drop member_badges in a way that does NOT fail if the table is already gone (it must work twice in a row).

