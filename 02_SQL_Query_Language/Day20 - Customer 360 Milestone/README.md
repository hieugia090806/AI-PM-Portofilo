# Day 20: Customer 360 🧭 (Phase 2 milestone)

> **Phase 2: Intermediate** · ⏱️ 60 minutes (split over two sessions if needed)

## What you will build

The marketing team wants a **Customer 360** view: everything about every customer in one place, plus leaderboards for cities, products and sales reps. This is exactly the kind of table that feeds a CRM dashboard or a churn prediction model.

You will need everything from Phase 2: joins (inner, left, self), aggregates, subqueries and especially **CTEs** to keep the queries readable.

## Strategy that works

1. Build one CTE per "fact" (orders stats, spend, ratings), each grouped by `customer_id`.
2. Start the final `SELECT` from the table that has **all** the rows you want (`customers`).
3. `LEFT JOIN` each CTE and `COALESCE` the missing values.

Never join `payments` and `order_items` (or several one-to-many tables) directly in one `GROUP BY`: aggregate each in its own CTE first, otherwise totals get multiplied (the fan-out trap from Day 13).

## Your tasks (in `queries.sql`)

1. **`q1_customer_360`**: One row per customer (ALL 60): customer_id, full_name, city, valid_orders, total_spent (0 if none), avg_rating_given (2 decimals, NULL if no reviews) and last_order_date (latest valid order, NULL if none). Order by total_spent descending, then customer_id.  
   ↳ columns: `customer_id, full_name, city, valid_orders, total_spent, avg_rating_given, last_order_date` · rows: 60
2. **`q2_city_leaderboard`**: Per city: city, customers (all customers), buyers (customers with a payment), revenue (0 if none) and revenue_per_customer (revenue / customers, 0 decimals). Order by revenue descending.  
   ↳ columns: `city, customers, buyers, revenue, revenue_per_customer` · rows: 7
3. **`q3_product_scorecard`**: Top 10 active products by item revenue from valid orders: product (name), category (name), units, revenue (0 decimals), avg_rating (2 decimals, NULL if no reviews) and reviews (count, 0 if none). Order by revenue descending, then product.  
   ↳ columns: `product, category, units, revenue, avg_rating, reviews` · rows: 10
4. **`q4_sales_rep_performance`**: For every 'Sales Rep': sales_rep (full_name), manager (manager's full_name), store_orders (valid store orders, 0 if none) and revenue (payments of their orders, 0 if none). Order by revenue descending, then sales_rep.  
   ↳ columns: `sales_rep, manager, store_orders, revenue` · rows: 7
5. **`q5_repeat_rate`**: One row: buyers (customers with at least 1 valid order), repeat_buyers (at least 2 valid orders) and repeat_rate_pct (1 decimal).  
   ↳ columns: `buyers, repeat_buyers, repeat_rate_pct` · rows: 1
6. **`q6_dormant_vips`**: VIPs at risk: customers who spent at least 20,000,000 in total but whose latest valid order is before 2026-03-01. Show customer_id, full_name, total_spent and last_order_date. Order by total_spent descending.  
   ↳ columns: `customer_id, full_name, total_spent, last_order_date` · rows: 11

## How to check your work

```bash
python run.py 20 q1_customer_360
cd "Day20 - Customer 360 Milestone" && python -m pytest -v
```

<details>
<summary>💡 Hints</summary>

* `q1`: 60 rows: if you have fewer, an INNER JOIN dropped customers without orders.
* `q2`: `COUNT(c.customer_id)` counts everyone, `COUNT(s.customer_id)` only those with spend.
* `q5`: count orders per customer in a CTE first, then aggregate the CTE.

</details>

## Stretch goals ⭐

1. Turn `q1` into a view (Day 24) and export it to CSV with Python (Day 30 shows how).
2. Add a `favourite_category` column to `q1` (the category with the most units bought). This needs Day 21's window functions!

## Phase 2 review ✅

You can now combine tables in every way (INNER, LEFT, self and cross joins), nest queries, stack results with set operations, structure logic with CTEs, and create and change tables and data. That is the core skill set of a data analyst.
