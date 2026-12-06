# Day 08: Aggregate Functions ∑

> **Phase 1: Basics** · ⏱️ 45 minutes

## What you will learn

Aggregate functions squeeze many rows into one number: how many, how much, on average. Every dashboard and every data summary you will ever build starts here.

## Concepts

| Function | Meaning | NULLs |
|----------|---------|-------|
| `COUNT(*)` | number of rows | counts every row |
| `COUNT(col)` | rows where `col` is not NULL | ignored |
| `COUNT(DISTINCT col)` | number of different values | ignored |
| `SUM(col)` | total | ignored |
| `AVG(col)` | mean | ignored (they do **not** count as 0!) |
| `MIN(col)` / `MAX(col)` | smallest / largest | ignored |
| `SUM(condition)` | counts rows where the condition is true (SQLite trick) | |

`WHERE` filters rows **before** aggregation: `SELECT COUNT(*) FROM orders WHERE status = 'delivered'`.

## Your tasks (in `queries.sql`)

1. **`q1_customer_counts`**: Show total_customers, with_email (customers having an email) and with_phone.  
   ↳ columns: `total_customers, with_email, with_phone` · rows: 1
2. **`q2_price_stats`**: Show min_price, max_price and avg_price (rounded to 0 decimals) of all products.  
   ↳ columns: `min_price, max_price, avg_price` · rows: 1
3. **`q3_total_revenue`**: Show total_revenue (sum of all payment amounts) and payment_count.  
   ↳ columns: `total_revenue, payment_count` · rows: 1
4. **`q4_distinct_buyers`**: Show buyers: how many different customers have placed at least one order.  
   ↳ columns: `buyers` · rows: 1
5. **`q5_delivered_2025`**: Show delivered_2025: the number of delivered orders placed in 2025.  
   ↳ columns: `delivered_2025` · rows: 1
6. **`q6_review_summary`**: Show avg_rating (2 decimals), review_count and five_star (number of 5 star reviews). Tip: SUM(rating = 5) counts the true conditions.  
   ↳ columns: `avg_rating, review_count, five_star` · rows: 1
7. **`q7_sales_volume`**: From order_items show units_sold (total quantity) and gross_sales (sum of quantity * unit_price * (1 - discount), rounded to 0 decimals).  
   ↳ columns: `units_sold, gross_sales` · rows: 1
8. **`q8_sales_rep_salaries`**: For employees with title 'Sales Rep' show reps, avg_salary (0 decimals) and salary_range (max - min).  
   ↳ columns: `reps, avg_salary, salary_range` · rows: 1

## How to check your work

```bash
python run.py 8
cd "Day08 - Aggregate Functions" && python -m pytest -v
```

<details>
<summary>💡 Hints</summary>

* `COUNT(email)` skips NULL emails; that is exactly what `with_email` needs.
* In PostgreSQL the `SUM(rating = 5)` trick does not work; you would write `COUNT(*) FILTER (WHERE rating = 5)` or `SUM(CASE WHEN rating = 5 THEN 1 ELSE 0 END)`.

</details>

## Stretch goals ⭐

1. Compute the median product price (hint: order by price and use `LIMIT 1 OFFSET (SELECT COUNT(*) FROM products) / 2`).
2. What percentage of orders were cancelled? Return one number with 1 decimal.

## Self-check questions

* If 3 rows have scores `10, NULL, 20`, what is `AVG(score)`? What would it be if NULL meant 0?
* Can you write `SELECT name, MAX(price) FROM products`? What does SQLite return, and why does PostgreSQL refuse it?
