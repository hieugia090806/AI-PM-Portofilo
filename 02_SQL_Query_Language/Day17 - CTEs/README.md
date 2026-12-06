# Day 17: CTEs (WITH) 🧱

> **Phase 2: Intermediate** · ⏱️ 45 to 60 minutes

## What you will learn

Nested subqueries quickly become unreadable. A **Common Table Expression** (`WITH name AS (...)`) gives a subquery a name, so a complex question becomes a sequence of small, readable steps, like variables in Python.

## Concepts

| Concept | Example |
|---------|---------|
| One CTE | `WITH totals AS (SELECT ...) SELECT * FROM totals;` |
| Several CTEs | `WITH a AS (...), b AS (SELECT ... FROM a) SELECT ... FROM b;` |
| Reuse | a CTE can be referenced several times (even joined to itself, q2) |
| Readability | each CTE answers one sub-question |
| Recursive CTEs | `WITH RECURSIVE ...` walks trees and generates series (Day 23) |

### Thinking in steps

"Which city brings the most revenue per customer?"

```
WITH customer_spend AS (...)     -- step 1: revenue per customer
, city_stats AS (...)            -- step 2: aggregate customers per city
SELECT ... FROM city_stats ...   -- step 3: final answer
```

This is also how data pipelines in dbt (a popular analytics engineering tool) are written.

## Your tasks (in `queries.sql`)

1. **`q1_above_average_spenders`**: With a CTE named customer_totals (customer_id, total_spent), show customers whose total_spent is above the average total_spent. Columns: customer_id, total_spent. Order by total_spent descending.  
   ↳ columns: `customer_id, total_spent` · rows: 19
2. **`q2_month_over_month`**: With a CTE monthly (month 'YYYY-MM' of paid_at, revenue), show month, revenue and prev_revenue (the previous month's revenue, NULL for the first month) by joining the CTE to itself. Tip: the previous month of m is strftime('%Y-%m', date(m || '-01', '-1 month')). Order by month.  
   ↳ columns: `month, revenue, prev_revenue` · rows: 18
3. **`q3_category_share`**: Using two CTEs (category_revenue and total), show category (name), revenue (sum of line totals for orders not cancelled/returned, 0 decimals) and share_pct (1 decimal). Order by revenue descending.  
   ↳ columns: `category, revenue, share_pct` · rows: 10
4. **`q4_spend_segments`**: Segment EVERY customer by total_spent (0 if no payments): 'high' (>= 50,000,000), 'medium' (>= 10,000,000), 'low' (> 0), 'none'. Show segment, customers (count) and avg_spent (0 decimals). Order by avg_spent descending.  
   ↳ columns: `segment, customers, avg_spent` · rows: 4
5. **`q5_best_month_per_year`**: With a CTE of monthly revenue (year, month, revenue), show for each year the month with the highest revenue. Columns: year, month, revenue. Order by year.  
   ↳ columns: `year, month, revenue` · rows: 2
6. **`q6_city_report`**: With CTEs, build one row per city: city, customers (all customers living there), buyers (customers with at least one payment) and revenue (0 if none). Order by revenue descending, then city.  
   ↳ columns: `city, customers, buyers, revenue` · rows: 7

## How to check your work

```bash
python run.py 17 q2_month_over_month
cd "Day17 - CTEs" && python -m pytest -v
```

<details>
<summary>💡 Hints</summary>

* `FROM category_revenue, total` is a cross join with a one-row table: an easy way to bring a grand total onto every row.
* `q4`: start from `customers` with LEFT JOINs so customers with no payments get `total_spent = 0`.
* `q6`: `COUNT(cs.customer_id)` only counts customers who have a matching spend row.

</details>

## Stretch goals ⭐

1. Add a `growth_pct` column to `q2`: `(revenue - prev_revenue) * 100.0 / prev_revenue`.
2. Rewrite one of your Day 15 subquery answers as a CTE.

## Self-check questions

* Is a CTE stored like a table? When does it disappear?
* What is the difference between a CTE and a view (Day 24)?
