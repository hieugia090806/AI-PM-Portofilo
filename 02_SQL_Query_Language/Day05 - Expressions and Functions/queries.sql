-- Day 05: Expressions and Functions
-- How to use this file:
--   * Write ONE SQL statement under each "-- name:" block (replace the empty space).
--   * Do not rename or delete the "-- name:" lines: the tests look for them.
--   * Try a single query:   python run.py DAY NAME      (from the top folder)
--   * Grade the whole day:  python -m pytest -v          (from this folder)

-- name: q1_profit_margin
-- Task: For every product show name, price, cost, profit (price - cost) and margin_pct
--   (profit as a percentage of price, rounded to 1 decimal). Order by margin_pct descending, then name.


-- name: q2_full_names
-- Task: Show customer_id, full_name (first_name + ' ' + last_name) and last_name_upper (last name in capitals)
--   for customers in city 3. Order by customer_id.


-- name: q3_email_domain
-- Task: Show customer_id and domain (the part of the email after '@') for customers that have an email.
--   Order by customer_id. Use SUBSTR and INSTR.


-- name: q4_longest_names
-- Task: Show name and name_length of the 5 products with the longest names (ties: name A to Z).


-- name: q5_price_in_millions
-- Task: Show name and price_million (price in millions of VND, rounded to 2 decimals) for products in category 6.
--   Order by price_million descending.


-- name: q6_line_totals
-- Task: For order_items of orders 1 to 5, show order_id, product_id, quantity and line_total
--   = quantity * unit_price * (1 - discount), rounded to 0 decimals. Order by order_id, product_id.


-- name: q7_pretty_phone
-- Task: Show customer_id and pretty_phone, the phone formatted as '0912 345 678' (4, 3, 3 digits),
--   for customers with a phone. Order by customer_id.


-- name: q8_sale_price
-- Task: Black Friday: show name, price and sale_price (price minus 15%, as a whole INTEGER number using CAST)
--   for products in category 7. Order by product_id.

