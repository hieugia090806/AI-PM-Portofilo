# Day 22: Window Functions, Analytics 📈

> **Phase 3: Advanced** · ⏱️ 45 to 60 minutes

## What you will learn

The time-series side of window functions: running totals, month over month growth, moving averages, and "time since the previous event". These are standard **features for forecasting and churn models**: lags, rolling means and recency.

## Concepts

| Concept | Example |
|---------|---------|
| Running total | `SUM(x) OVER (ORDER BY month)` |
| Previous / next row | `LAG(x) OVER (ORDER BY month)`, `LEAD(x) OVER (...)` |
| Offset and default | `LAG(x, 2, 0)`: two rows back, `0` if none |
| Moving window | `AVG(x) OVER (ORDER BY month ROWS BETWEEN 2 PRECEDING AND CURRENT ROW)` |
| Per group | add `PARTITION BY customer_id` |
| Group average on every row | `AVG(price) OVER (PARTITION BY category_id)` |
| Named windows | `... OVER w ... WINDOW w AS (ORDER BY month)` (avoid repeating yourself) |

### Frames in one picture

```
ROWS BETWEEN 2 PRECEDING AND CURRENT ROW

month:  Jan  Feb  Mar  Apr  May
                 [Mar  Apr  May]   ← window used for May
```

⚠️ With `ORDER BY` and no frame, SQL uses `RANGE BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW`, a running total, where **ties** are included together. Use `ROWS` when you want exactly N rows.

## Your tasks (in `queries.sql`)

1. **`q1_running_revenue`**: month, revenue and cumulative_revenue (running total from the first month). Order by month.  
   ↳ columns: `month, revenue, cumulative_revenue` · rows: 18
2. **`q2_month_over_month`**: month, revenue, prev_revenue (LAG) and growth_pct ((revenue - prev) * 100.0 / prev, 1 decimal, NULL for the first month). Order by month.  
   ↳ columns: `month, revenue, prev_revenue, growth_pct` · rows: 18
3. **`q3_moving_average`**: month, revenue and moving_avg_3m: the average of this month and the 2 previous months (ROWS BETWEEN 2 PRECEDING AND CURRENT ROW), 0 decimals. Order by month.  
   ↳ columns: `month, revenue, moving_avg_3m` · rows: 18
4. **`q4_days_between_orders`**: For customers 1 to 5: customer_id, order_id, order_date and days_since_prev (whole days since the customer's previous order, NULL for the first). Order by customer_id, order_date, order_id.  
   ↳ columns: `customer_id, order_id, order_date, days_since_prev` · rows: 19
5. **`q5_customer_running_spend`**: For customer 11: payment_id, paid_at, amount and running_total (cumulative by paid_at, then payment_id). Order by paid_at, payment_id.  
   ↳ columns: `payment_id, paid_at, amount, running_total` · rows: 20
6. **`q6_price_vs_category`**: For every product: name, category_id, price, category_avg (average price in its category, 0 decimals) and diff_from_avg (price - category_avg, 0 decimals). Order by category_id, price descending, name.  
   ↳ columns: `name, category_id, price, category_avg, diff_from_avg` · rows: 36
7. **`q7_next_order_gap`**: For orders of customer 11: order_id, order_date, next_order_date (LEAD) and is_last (1 if there is no next order, else 0). Order by order_date, order_id.  
   ↳ columns: `order_id, order_date, next_order_date, is_last` · rows: 21

## How to check your work

```bash
python run.py 22 q3_moving_average
cd "Day22 - Window Functions Analytics" && python -m pytest -v
```

<details>
<summary>💡 Hints</summary>

* `q2` repeats `LAG(revenue) OVER (ORDER BY month)` three times. Try the `WINDOW w AS (ORDER BY month)` clause to tidy it.
* `julianday(a) - julianday(LAG(a) OVER (...))` gives days between two dates.

</details>

## Stretch goals ⭐

1. Year over year growth: compare each month with the same month last year (`LAG(revenue, 12)`).
2. For each customer, the average gap between orders. Who orders most regularly?

## Self-check questions

* Why does the first month have `NULL` growth?
* What is the difference between `ROWS` and `RANGE` frames when two rows have the same date?
