# Day 19: Modifying Data ✍️

> **Phase 2: Intermediate** · ⏱️ 45 minutes

## What you will learn

Fill the loyalty tables from Day 18 with real data: insert rows, copy data with `INSERT ... SELECT`, update and delete with conditions, and the very useful **upsert** (insert or update).

The empty loyalty tables are created for you by `setup.sql`.

## Concepts

| Concept | Example |
|---------|---------|
| Insert rows | `INSERT INTO t (a, b) VALUES (1, 'x'), (2, 'y');` |
| Insert from a query | `INSERT INTO t (a, b) SELECT ... FROM ...;` |
| Update | `UPDATE t SET col = expr WHERE condition;` |
| Update from another table | `SET tier_id = (SELECT ... WHERE ... = t.col)` (correlated) |
| Delete | `DELETE FROM t WHERE condition;` |
| Upsert | `INSERT ... ON CONFLICT (key) DO UPDATE SET col = col + excluded.col;` |
| `excluded` | the row you **tried** to insert |
| Return changed rows | `... RETURNING *` (SQLite 3.35+, PostgreSQL) |

### ⚠️ Safety rule

An `UPDATE` or `DELETE` **without `WHERE`** changes every row. Before running one on real data:

1. Write it as a `SELECT` with the same `WHERE` and check which rows it hits.
2. Run it inside a transaction (Day 25) so you can `ROLLBACK`.

## Your tasks (in `queries.sql`)

1. **`insert_tiers`**: Insert 4 tiers (tier_id, name, min_points, discount_pct): (1, 'Bronze', 0, 0), (2, 'Silver', 1000, 5), (3, 'Gold', 5000, 10), (4, 'Diamond', 20000, 15).
2. **`enrol_buyers`**: Enrol every customer who has at least one payment, in tier 1, with points = their total payments / 10000 (integer division). Use INSERT INTO ... SELECT.
3. **`review_bonus`**: Give 500 bonus points to every member who has written at least one review.
4. **`assign_tiers`**: Set each member's tier_id to the highest tier whose min_points is <= the member's points. Use a correlated subquery inside UPDATE ... SET.
5. **`remove_lapsed`**: Delete members who have NO order in 2026 that was not cancelled.
6. **`upsert_points`**: Customer 7 (not a member) and customer 26 each earn 300 points. In ONE INSERT statement, insert them into tier 1 with 300 points, or, if they are already members, ADD 300 to their points. Use INSERT ... ON CONFLICT (customer_id) DO UPDATE SET points = points + excluded.points.
7. **`book_price_increase`**: Tech books (category_id 10) get 5% more expensive. Update their price to price * 1.05 rounded to the nearest 1,000 VND, stored as an INTEGER.

## How to check your work

```bash
python run.py 19        # from the top folder: runs every block and prints the result of the last statement
cd "Day19 - Modifying Data" && python -m pytest -v
```

<details>
<summary>💡 Hints</summary>

* In `assign_tiers`, inside the subquery `loyalty_members.points` refers to the row being updated.
* Integer division in SQLite: `SUM(p.amount) / 10000` is an integer when both sides are integers.
* Rounding to the nearest thousand: `ROUND(x / 1000.0) * 1000`.

</details>

## Stretch goals ⭐

1. Add `RETURNING customer_id, points` to the upsert and look at the output with `python run.py 19 upsert_points`.
2. Write the "remove lapsed" rule with `NOT EXISTS` instead of `NOT IN`.

## Self-check questions

* What is the danger of `NOT IN (subquery)` if the subquery can return NULL? Is it a problem here?
* What is the difference between `DELETE FROM t` and `DROP TABLE t`?
