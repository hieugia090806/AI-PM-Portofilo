-- Day 03: Patterns and NULL
-- How to use this file:
--   * Write ONE SQL statement under each "-- name:" block (replace the empty space).
--   * Do not rename or delete the "-- name:" lines: the tests look for them.
--   * Try a single query:   python run.py DAY NAME      (from the top folder)
--   * Grade the whole day:  python -m pytest -v          (from this folder)

-- name: q1_gmail_users
-- Task: Show first_name, last_name and email of customers whose email ends with '@gmail.com'.


-- name: q2_last_name_t
-- Task: Show customer_id and last_name of customers whose last name starts with 'T'.


-- name: q3_book_in_name
-- Task: Show the name of products whose name contains the word 'book' anywhere (any case).


-- name: q4_missing_email
-- Task: Show customer_id and first_name of customers with no email (NULL).


-- name: q5_incomplete_contact
-- Task: Show customer_id, email and phone of customers missing an email OR a phone.


-- name: q6_best_contact
-- Task: Show customer_id and a column contact holding the email, or the phone if there is no email,
--   or the text 'no contact' if both are missing. Use COALESCE.


-- name: q7_top_categories
-- Task: Show category_id and name of the top level categories (no parent).


-- name: q8_silent_bad_reviews
-- Task: Show review_id, product_id and rating of reviews rated 2 or lower that have no comment.

