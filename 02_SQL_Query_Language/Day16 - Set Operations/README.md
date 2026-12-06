# Day 16: Set Operations ➕➖

> **Phase 2: Intermediate** · ⏱️ 45 minutes

## What you will learn

Joins put tables **side by side** (more columns). Set operations stack results **on top of each other** (more rows), or compare two lists.

## Concepts

| Operator | Meaning | Duplicates |
|----------|---------|-----------|
| `UNION ALL` | A then B | kept (fast) |
| `UNION` | A or B | removed |
| `INTERSECT` | in A **and** in B | removed |
| `EXCEPT` | in A but **not** in B (PostgreSQL also accepts `EXCEPT`; Oracle calls it `MINUS`) | removed |

Rules:

* Both queries must return the **same number of columns**, with compatible types.
* Column names come from the **first** query.
* One `ORDER BY` at the very end sorts the combined result.

Prefer `UNION ALL` unless you really need to remove duplicates: `UNION` has to sort or hash everything.

## Your tasks (in `queries.sql`)

1. **`q1_people_directory`**: One list of everyone: customers (first_name || ' ' || last_name) and employees (full_name). Columns: name and type ('customer' or 'employee'). Keep duplicates. Order by type, name.  
   ↳ columns: `name, type` · rows: 75
2. **`q2_active_cities`**: Show city_id of every city that has customers OR employees (each city once). Order by city_id.  
   ↳ columns: `city_id` · rows: 7
3. **`q3_reviewed_and_sold_in_june`**: Show product_id of products that were reviewed at least once AND appear in an order placed in June 2026. Use INTERSECT. Order by product_id.  
   ↳ columns: `product_id` · rows: 28
4. **`q4_buyers_without_reviews`**: Show customer_id of customers who placed an order but never wrote a review. Use EXCEPT. Order by customer_id.  
   ↳ columns: `customer_id` · rows: 6
5. **`q5_union_vs_union_all`**: One row with union_all_rows (number of rows of: customer_id from orders UNION ALL customer_id from reviews) and union_rows (same but with UNION).  
   ↳ columns: `union_all_rows, union_rows` · rows: 1
6. **`q6_activity_feed`**: The 10 latest activities: orders (day = order_date, kind = 'order') and reviews (day = created_at, kind = 'review'), with customer_id. Columns: day, kind, customer_id. Order by day descending, then kind, then customer_id.  
   ↳ columns: `day, kind, customer_id` · rows: 10

## How to check your work

```bash
python run.py 16 q6_activity_feed
cd "Day16 - Set Operations" && python -m pytest -v
```

<details>
<summary>💡 Hints</summary>

* `q5`: put each set operation in a subquery and `COUNT(*)` it.
* `EXCEPT` is a clean alternative to the LEFT JOIN anti-join from Day 12 when you only need the key column.

</details>

## Stretch goals ⭐

1. Customers who ordered through **both** the app and a store (INTERSECT of two filtered queries).
2. Rewrite `q4` with `NOT EXISTS`. Do you get the same rows?

## Self-check questions

* What is the difference between a JOIN and a UNION?
* Why can UNION be much slower than UNION ALL on big tables?
