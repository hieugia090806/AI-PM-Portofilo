# Day 09: GROUP BY and HAVING 🧺

> **Phase 1: Basics** · ⏱️ 45 minutes

## What you will learn

Yesterday's aggregates gave one number for the whole table. `GROUP BY` gives one number **per group**: orders per status, revenue per month, customers per city. `HAVING` then filters the groups.

## Concepts

| Concept | Example |
|---------|---------|
| One row per group | `SELECT status, COUNT(*) FROM orders GROUP BY status` |
| Group by an expression | `GROUP BY strftime('%Y-%m', order_date)` |
| Several group columns | `GROUP BY channel, status` |
| Filter groups | `HAVING COUNT(*) >= 10` |
| `WHERE` vs `HAVING` | `WHERE` filters **rows before** grouping, `HAVING` filters **groups after** |

### The order SQL actually runs your query

```
FROM → WHERE → GROUP BY → HAVING → SELECT → ORDER BY → LIMIT
```

This explains most "why does this not work?" moments: `WHERE COUNT(*) > 5` fails because counting has not happened yet when `WHERE` runs.

**Golden rule:** every column in `SELECT` must either be in `GROUP BY` or be inside an aggregate function. (SQLite is lenient and lets you break it; PostgreSQL will not, so do not get used to it.)

## Your tasks (in `queries.sql`)

1. **`q1_orders_by_status`**: Show status and orders (number of orders) per status. Order by orders descending, then status.  
   ↳ columns: `status, orders` · rows: 5
2. **`q2_customers_per_city`**: Show city_id and customers (count) per city. Order by customers descending, then city_id.  
   ↳ columns: `city_id, customers` · rows: 7
3. **`q3_category_price_range`**: Per category_id show products (count), min_price and max_price. Order by category_id.  
   ↳ columns: `category_id, products, min_price, max_price` · rows: 10
4. **`q4_revenue_by_method`**: Per payment method show method, payments (count) and revenue (sum of amount). Order by revenue descending.  
   ↳ columns: `method, payments, revenue` · rows: 4
5. **`q5_monthly_orders`**: Show month ('YYYY-MM') and orders (count) for every month. Order by month.  
   ↳ columns: `month, orders` · rows: 18
6. **`q6_loyal_customers`**: Show customer_id and orders for customers with at least 10 orders (any status). Order by orders descending, then customer_id.  
   ↳ columns: `customer_id, orders` · rows: 8
7. **`q7_popular_products`**: Show product_id and units (total quantity sold, from order_items) for products with at least 30 units. Order by units descending, then product_id.  
   ↳ columns: `product_id, units` · rows: 8
8. **`q8_channel_status_matrix`**: Show channel, status and orders for every channel and status combination that exists. Order by channel, then status.  
   ↳ columns: `channel, status, orders` · rows: 14

## How to check your work

```bash
python run.py 9 q5_monthly_orders
cd "Day09 - GROUP BY and HAVING" && python -m pytest -v
```

<details>
<summary>💡 Hints</summary>

* SQLite lets you use a SELECT alias in `GROUP BY` (`GROUP BY month`). In PostgreSQL that works too, but in some databases you must repeat the expression.
* `HAVING SUM(quantity) >= 30` works; `HAVING units >= 30` also works in SQLite.

</details>

## Stretch goals ⭐

1. Which month had the highest share of cancelled orders?
2. Average number of items per order (count `order_items` rows per order, then average those counts: you will need Day 15 or 17 techniques, or try it now!).

## Self-check questions

* Explain in your own words why `WHERE` cannot use `COUNT(*)`.
* What does `GROUP BY channel, status` produce that two separate `GROUP BY`s do not?
