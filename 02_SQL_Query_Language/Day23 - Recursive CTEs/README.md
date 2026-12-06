# Day 23: Recursive CTEs 🌳

> **Phase 3: Advanced** · ⏱️ 45 to 60 minutes

## What you will learn

A recursive CTE refers to **itself**, which lets SQL walk trees (org charts, category hierarchies, file systems, graphs) and generate sequences (calendars with no missing days, number series).

## Concepts

```sql
WITH RECURSIVE numbers(x) AS (
    SELECT 1                                   -- 1) anchor: the starting row(s)
    UNION ALL
    SELECT x + 1 FROM numbers WHERE x < 10     -- 2) recursive step: uses the previous rows
)                                              -- 3) stops when the step returns no rows
SELECT x FROM numbers;
```

| Pattern | Anchor | Step |
|---------|--------|------|
| Number / date series | first value | `+1` until the limit |
| Top-down tree | the root (`manager_id IS NULL`) | children: `JOIN cte ON child.parent = cte.id` |
| Everything under a node | the node's children | their children, and so on |
| Build a path | `name AS path` | `cte.path || ' > ' || child.name` |

⚠️ Always make sure the recursion **stops** (a `WHERE` limit, or a tree that ends). A cycle in the data would loop forever.

## Your tasks (in `queries.sql`)

1. **`q1_numbers`**: Generate the numbers 1 to 10 in a column x with a recursive CTE. Order by x.  
   ↳ columns: `x` · rows: 10
2. **`q2_june_calendar`**: Every date of June 2026 ('2026-06-01' to '2026-06-30') in a column day. Order by day.  
   ↳ columns: `day` · rows: 30
3. **`q3_daily_orders_with_zeros`**: day and orders (number of orders that day, 0 when none) for EVERY day of June 2026. Order by day.  
   ↳ columns: `day, orders` · rows: 30
4. **`q4_org_chart`**: The company hierarchy: employee_id, full_name, level (CEO = 1) and path, the chain of names from the CEO separated by ' > ' (e.g. 'Tran Quoc Bao > Le Thu Ha'). Order by path.  
   ↳ columns: `employee_id, full_name, level, path` · rows: 15
5. **`q5_sales_organisation`**: Everyone who works under the Head of Sales (employee 2) at ANY depth (not including employee 2): employee_id, full_name, title. Order by employee_id.  
   ↳ columns: `employee_id, full_name, title` · rows: 10
6. **`q6_category_paths`**: category_id, depth (top level = 1) and path (e.g. 'Electronics > Accessories > Gaming Accessories') for every category. Order by path.  
   ↳ columns: `category_id, depth, path` · rows: 14
7. **`q7_revenue_by_root_category`**: Item revenue (quantity * unit_price * (1 - discount), orders not cancelled) rolled up to the ROOT category (Electronics, Home, Books, Fashion), correctly handling deeper levels like Gaming Accessories. Columns: root_category and revenue (0 decimals). Order by revenue descending.  
   ↳ columns: `root_category, revenue` · rows: 4

## How to check your work

```bash
python run.py 23 q4_org_chart
cd "Day23 - Recursive CTEs" && python -m pytest -v
```

<details>
<summary>💡 Hints</summary>

* `q3`: the calendar is the "grid" (Day 14 idea); LEFT JOIN the facts to it so empty days show `0`.
* `q7`: carry the root's name down the tree unchanged, then join products to the tree.
* Compare `q7` with Day 13's `q3`: the recursive version puts Gaming Accessories under Electronics instead of Accessories.

</details>

## Stretch goals ⭐

1. Show the **chain of command** upwards for one sales rep (start from the rep, step to the manager).
2. Generate the first 20 Fibonacci numbers with a recursive CTE carrying two columns.

## Self-check questions

* What are the two parts of every recursive CTE, and what makes it stop?
* Why is a calendar table useful for time-series charts and forecasting models?
