# Day 24: Views and Indexes ⚡

> **Phase 3: Advanced** · ⏱️ 45 minutes

## What you will learn

* **Views** save a query under a name, so analysts and dashboards can `SELECT * FROM v_customer_spend` without rewriting the logic.
* **Indexes** make lookups fast, like the index at the back of a book. You will read **query plans** to prove the database actually uses them.

## Concepts

| Concept | Example |
|---------|---------|
| Create a view | `CREATE VIEW v_name AS SELECT ...;` |
| A view stores the query, not the data | results are always up to date |
| Drop a view | `DROP VIEW IF EXISTS v_name;` |
| Create an index | `CREATE INDEX idx_name ON table (col1, col2);` |
| Composite index | useful for `WHERE col1 = ? AND col2 >= ?` (left-most columns first!) |
| Partial index | `CREATE INDEX ... WHERE status IN ('pending', 'shipped');` small and fast |
| Unique index | `CREATE UNIQUE INDEX ...` also enforces uniqueness |
| Query plan | `EXPLAIN QUERY PLAN SELECT ...;` shows `SEARCH ... USING INDEX` vs `SCAN` |

### Reading a plan

```
SCAN orders                                              ← reads every row (slow on big tables)
SEARCH orders USING INDEX idx_orders_customer_date (...) ← jumps straight to the rows (fast)
```

Indexes are not free: they use disk space and slow down `INSERT`/`UPDATE`. Index the columns you **filter and join on** often.

> PostgreSQL also has **materialized views** (a view whose result is stored and refreshed on demand), handy for heavy dashboards.

## Your tasks (in `queries.sql`)

1. **`view_customer_spend`**: Create a view v_customer_spend with columns customer_id, payments (count) and total_spent (sum of payments.amount), one row per customer who has at least one payment.
2. **`view_monthly_kpis`**: Create a view v_monthly_kpis with columns month ('YYYY-MM' of order_date), orders (all orders), cancelled (cancelled orders) and cancel_rate_pct (1 decimal). One row per month.
3. **`index_orders_customer_date`**: Create an index idx_orders_customer_date on orders(customer_id, order_date).
4. **`index_payments_order`**: Create an index idx_payments_order on payments(order_id) (foreign keys are not indexed automatically!).
5. **`index_open_orders`**: Create a PARTIAL index idx_orders_open on orders(order_date) that only contains orders whose status is 'pending' or 'shipped'.
6. **`unique_index_product_name`**: Make product names unique with a UNIQUE index idx_products_name on products(name).

## How to check your work

```bash
python run.py sql "EXPLAIN QUERY PLAN SELECT * FROM orders WHERE customer_id = 11"
cd "Day24 - Views and Indexes" && python -m pytest -v
```

<details>
<summary>💡 Hints</summary>

* `SUM(status = 'cancelled')` counts cancelled orders (Day 08 trick).
* A partial index is only used when the query's `WHERE` clearly implies the index's `WHERE`.

</details>

## Stretch goals ⭐

1. Time a query before and after an index on a big table: generate 1,000,000 rows with a recursive CTE (Day 23) into a test table.
2. Create a view on top of another view. Is that a good idea for performance?

## Self-check questions

* Why does a composite index on `(customer_id, order_date)` help `WHERE customer_id = 11` but not `WHERE order_date = '2026-06-01'`?
* Name one downside of adding an index to every column.
