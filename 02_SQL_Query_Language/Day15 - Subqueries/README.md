# Day 15: Subqueries 🪆

> **Phase 2: Intermediate** · ⏱️ 45 minutes

## What you will learn

A subquery is a query inside another query. It lets you compare against a computed value ("above average"), filter by a list ("customers who bought a laptop"), or check existence ("has written a review").

## Concepts

| Kind | Where | Example |
|------|-------|---------|
| Scalar subquery (one value) | `WHERE`, `SELECT` | `WHERE price > (SELECT AVG(price) FROM products)` |
| List subquery | `IN` / `NOT IN` | `WHERE customer_id IN (SELECT customer_id FROM orders)` |
| `EXISTS` / `NOT EXISTS` | `WHERE` | `WHERE EXISTS (SELECT 1 FROM reviews r WHERE r.customer_id = c.customer_id)` |
| Correlated subquery | refers to the outer row | `(SELECT MAX(...) FROM orders o2 WHERE o2.customer_id = o.customer_id)` |
| Derived table | `FROM (subquery) AS t` | aggregate first, then aggregate again |

### ⚠️ The NOT IN + NULL trap

`WHERE x NOT IN (1, 2, NULL)` returns **no rows at all**, because `x <> NULL` is unknown. If the subquery can return NULLs, use `NOT EXISTS` instead. (Try: which `employee_id` values appear in `orders`? Some are NULL!)

## Your tasks (in `queries.sql`)

1. **`q1_above_average_price`**: Show name and price of products priced above the average product price. Order by price descending.  
   ↳ columns: `name, price` · rows: 8
2. **`q2_laptop_buyers`**: Show customer_id and first_name of customers who bought at least one product in category 6 (Laptops). Use WHERE customer_id IN (subquery). Order by customer_id.  
   ↳ columns: `customer_id, first_name` · rows: 29
3. **`q3_latest_order_per_customer`**: Show customer_id, order_id and order_date of each customer's most recent order, using a CORRELATED subquery (MAX(order_date) for the same customer). Order by customer_id, order_id.  
   ↳ columns: `customer_id, order_id, order_date` · rows: 52
4. **`q4_reviewers`**: Show customer_id and first_name of customers who wrote at least one review. Use EXISTS. Order by customer_id.  
   ↳ columns: `customer_id, first_name` · rows: 46
5. **`q5_lapsed_customers`**: Show customer_id of customers who ordered in 2025 but have NO order in 2026. Use NOT EXISTS. Order by customer_id.  
   ↳ columns: `customer_id` · rows: 11
6. **`q6_review_counts`**: Show name and review_count (a correlated subquery inside SELECT) for the 10 most reviewed products. Ties: name A to Z.  
   ↳ columns: `name, review_count` · rows: 10
7. **`q7_average_customer_spend`**: One row with avg_customer_spend: the average of per-customer totals (sum of payments.amount per customer), rounded to 0 decimals. Use a subquery in FROM (a derived table).  
   ↳ columns: `avg_customer_spend` · rows: 1
8. **`q8_priciest_in_category`**: Show category_id, name and price of the most expensive product in each category (correlated subquery). Order by category_id.  
   ↳ columns: `category_id, name, price` · rows: 10

## How to check your work

```bash
python run.py 15 q3_latest_order_per_customer
cd "Day15 - Subqueries" && python -m pytest -v
```

<details>
<summary>💡 Hints</summary>

* A correlated subquery runs once per outer row (conceptually), so give the inner table its own alias (`o2`).
* `q3`: a customer with two orders on the same latest day appears twice, which is correct.
* `EXISTS` only cares whether a row exists, so `SELECT 1` inside is the convention.

</details>

## Stretch goals ⭐

1. Rewrite `q2` with a JOIN and `DISTINCT`. Which reads better?
2. Show employees whose salary is above the average salary **of their own title**.

## Self-check questions

* Why can `NOT IN` return zero rows when the subquery contains a NULL?
* When does a correlated subquery become slow, and what could replace it (hint: Day 17 CTEs or Day 21 window functions)?
