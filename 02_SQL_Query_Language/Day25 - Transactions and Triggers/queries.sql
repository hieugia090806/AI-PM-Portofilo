-- Day 25: Transactions and triggers
-- How to use this file:
--   * Each "-- name:" block is a SCRIPT (one or more statements ending with ;).
--   * The tests run the blocks in order on a fresh database and then check the data.
--   * Grade: python -m pytest -v   (from this folder)

-- name: trigger_reduce_stock
-- Task: Create a trigger trg_reduce_stock that runs AFTER INSERT ON order_items and lowers the product's stock
--   by the inserted quantity. (products.stock has CHECK (stock >= 0), so overselling will now fail.)


-- name: price_audit
-- Task: Create table price_audit (audit_id INTEGER PRIMARY KEY, product_id INTEGER, old_price INTEGER,
--   new_price INTEGER) and a trigger trg_price_audit AFTER UPDATE OF price ON products that inserts one audit row
--   WHEN the price really changed (OLD.price <> NEW.price).


-- name: verified_reviews_only
-- Task: Create a trigger trg_verified_review BEFORE INSERT ON reviews that aborts with the message
--   'review requires a delivered purchase' unless the customer has a 'delivered' order containing that product.
--   Use RAISE(ABORT, '...').


-- name: place_order_transaction
-- Task: In ONE transaction (BEGIN ... COMMIT) record order 301 for customer 5: orders row (301, 5, NULL,
--   '2026-06-30', 'pending', 'web', 15000), one order_items row (product 10, quantity 2, unit_price 290000,
--   discount 0) and a payments row (order 301, method 'momo', amount 595000, paid_at '2026-06-30 20:00:00').


-- name: rollback_mistake
-- Task: Start a transaction, accidentally double EVERY product price, then undo it with ROLLBACK.
--   (Prices must be unchanged afterwards and no audit rows may remain.)

