# Day 21: Window Functions, Ranking 🏆

> **Phase 3: Advanced** · ⏱️ 45 to 60 minutes

## What you will learn

`GROUP BY` collapses rows into one per group. A **window function** computes over a group of rows **but keeps every row**. That unlocks: numbering each customer's orders, top-N per category, quartiles, and "percentage of total" without subqueries. Window functions are the most requested advanced SQL skill in data and AI interviews.

## Concepts

| Concept | Example |
|---------|---------|
| Window syntax | `FUNCTION() OVER (PARTITION BY ... ORDER BY ...)` |
| `PARTITION BY` | restart the calculation for each group (like GROUP BY, but rows stay) |
| `ROW_NUMBER()` | 1, 2, 3, 4 (always unique) |
| `RANK()` | 1, 2, 2, 4 (ties share, then a gap) |
| `DENSE_RANK()` | 1, 2, 2, 3 (ties share, no gap) |
| `NTILE(n)` | split rows into n buckets of (almost) equal size |
| Aggregate as window | `SUM(x) OVER ()` = grand total on every row |
| Window over a GROUP BY | `SUM(SUM(amount)) OVER ()`: the inner SUM is the group total, the outer one is the window |
| Filter on a window | not allowed in `WHERE` (it runs too early): wrap the query in a CTE first |

```
price      ROW_NUMBER  RANK  DENSE_RANK
1,800,000  1           1     1
650,000    2           2     2
650,000    3           2     2
220,000    4           4     3
```

## Your tasks (in `queries.sql`)

1. **`q1_order_sequence`**: For customers 1 to 5 show customer_id, order_id, order_date and order_seq (1 for the customer's first order, 2 for the second... by order_date then order_id). Order by customer_id, order_seq.  
   ↳ columns: `customer_id, order_id, order_date, order_seq` · rows: 19
2. **`q2_rank_vs_dense_rank`**: For products in category 11 and 12 show name, category_id, price, price_rank (RANK by price descending within the category) and dense_price_rank (DENSE_RANK, same window). Order by category_id, price_rank, name.  
   ↳ columns: `name, category_id, price, price_rank, dense_price_rank` · rows: 7
3. **`q3_top2_per_category`**: The 2 most expensive products of each category: category_id, name, price and rn (1 or 2, by price descending, ties by product_id). Order by category_id, rn.  
   ↳ columns: `category_id, name, price, rn` · rows: 20
4. **`q4_first_order`**: Each customer's FIRST order: customer_id, order_id, order_date (earliest date, ties by order_id), using ROW_NUMBER. Order by customer_id.  
   ↳ columns: `customer_id, order_id, order_date` · rows: 52
5. **`q5_top3_customers_per_city`**: Top 3 spenders of each city: city (name), customer_id, total_spent and city_rank (RANK by total_spent descending). Order by city, city_rank, customer_id.  
   ↳ columns: `city, customer_id, total_spent, city_rank` · rows: 18
6. **`q6_spend_quartiles`**: Split buyers into 4 groups by total_spent with NTILE(4) (1 = top spenders; order the window by total_spent descending, then customer_id). Show customer_id, total_spent, spend_quartile. Order by total_spent descending, customer_id.  
   ↳ columns: `customer_id, total_spent, spend_quartile` · rows: 52
7. **`q7_payment_method_share`**: Without a CTE or subquery for the total: method, revenue and share_pct = revenue as a % of ALL revenue (1 decimal), using SUM(...) OVER (). Order by revenue descending.  
   ↳ columns: `method, revenue, share_pct` · rows: 4

## How to check your work

```bash
python run.py 21 q3_top2_per_category
cd "Day21 - Window Functions Ranking" && python -m pytest -v
```

<details>
<summary>💡 Hints</summary>

* Top-N per group = `ROW_NUMBER() OVER (PARTITION BY group ORDER BY metric DESC)` in a CTE, then `WHERE rn <= N`.
* Always add a tie-breaker (like `product_id`) inside the window's `ORDER BY` when you need a unique, repeatable order.

</details>

## Stretch goals ⭐

1. Find each customer's **second** order and the days between first and second order.
2. `PERCENT_RANK()` and `CUME_DIST()`: try them on product prices and explain the numbers.

## Self-check questions

* When would `RANK()` and `ROW_NUMBER()` give different answers to "top 3 products"?
* Why can you not write `WHERE ROW_NUMBER() OVER (...) <= 2`?
