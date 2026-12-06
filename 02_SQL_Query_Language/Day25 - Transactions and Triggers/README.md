# Day 25: Transactions and Triggers 🔒

> **Phase 3: Advanced** · ⏱️ 45 minutes

## What you will learn

* **Transactions** group several changes into one all-or-nothing unit. An order without its items, or a payment without its order, must never exist.
* **Triggers** run SQL automatically when data changes: keep stock up to date, write an audit log, block invalid data.

## Concepts

| Concept | Example |
|---------|---------|
| Start / finish | `BEGIN; ... COMMIT;` |
| Undo everything since BEGIN | `ROLLBACK;` |
| ACID | **A**tomic, **C**onsistent, **I**solated, **D**urable |
| Trigger timing | `BEFORE` / `AFTER` `INSERT` / `UPDATE [OF col]` / `DELETE` |
| New and old values | `NEW.col` (INSERT, UPDATE), `OLD.col` (UPDATE, DELETE) |
| Conditional trigger | `... WHEN OLD.price <> NEW.price BEGIN ... END;` |
| Reject a change | `SELECT RAISE(ABORT, 'message');` |

```sql
CREATE TRIGGER trg_name
AFTER INSERT ON order_items
BEGIN
    UPDATE products SET stock = stock - NEW.quantity WHERE product_id = NEW.product_id;
END;
```

> Use triggers with care: hidden logic surprises other developers. Many teams prefer to keep business rules in application code, and use triggers for audit logs and invariants.

## Your tasks (in `queries.sql`)

1. **`trigger_reduce_stock`**: Create a trigger trg_reduce_stock that runs AFTER INSERT ON order_items and lowers the product's stock by the inserted quantity. (products.stock has CHECK (stock >= 0), so overselling will now fail.)
2. **`price_audit`**: Create table price_audit (audit_id INTEGER PRIMARY KEY, product_id INTEGER, old_price INTEGER, new_price INTEGER) and a trigger trg_price_audit AFTER UPDATE OF price ON products that inserts one audit row WHEN the price really changed (OLD.price <> NEW.price).
3. **`verified_reviews_only`**: Create a trigger trg_verified_review BEFORE INSERT ON reviews that aborts with the message 'review requires a delivered purchase' unless the customer has a 'delivered' order containing that product. Use RAISE(ABORT, '...').
4. **`place_order_transaction`**: In ONE transaction (BEGIN ... COMMIT) record order 301 for customer 5: orders row (301, 5, NULL, '2026-06-30', 'pending', 'web', 15000), one order_items row (product 10, quantity 2, unit_price 290000, discount 0) and a payments row (order 301, method 'momo', amount 595000, paid_at '2026-06-30 20:00:00').
5. **`rollback_mistake`**: Start a transaction, accidentally double EVERY product price, then undo it with ROLLBACK. (Prices must be unchanged afterwards and no audit rows may remain.)

## How to check your work

```bash
cd "Day25 - Transactions and Triggers"
python -m pytest -v
```

<details>
<summary>💡 Hints</summary>

* In `verified_reviews_only`, put the check in `WHEN NOT EXISTS (...)` and the `RAISE` in the body.
* `place_order_transaction`: the payment amount is `2 × 290,000 + 15,000` shipping.
* In `rollback_mistake` the audit trigger fires too, but the ROLLBACK undoes the audit rows as well. That is atomicity!

</details>

## Stretch goals ⭐

1. Add a trigger that **restores** stock when an order's status changes to `'cancelled'`.
2. Make the "place order" transaction fail halfway on purpose (insert a product that does not exist) and check that nothing was saved.

## Self-check questions

* What would happen to stock if the order was saved but the program crashed before inserting its items, without a transaction?
* Why should a price audit trigger use `WHEN OLD.price <> NEW.price`?
