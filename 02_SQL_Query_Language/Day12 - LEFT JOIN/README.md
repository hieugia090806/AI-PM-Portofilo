# Day 12: LEFT JOIN 🕵️

> **Phase 2: Intermediate** · ⏱️ 45 minutes

## What you will learn

An INNER JOIN silently drops rows without a match. A **LEFT JOIN** keeps every row from the left table and fills the missing side with `NULL`. That lets you answer "who/what is **missing**?" questions: customers who never ordered, products nobody bought, orders not yet paid.

## Concepts

| Concept | Example |
|---------|---------|
| Keep all left rows | `FROM customers c LEFT JOIN orders o ON o.customer_id = c.customer_id` |
| Anti-join (find missing) | `... WHERE o.order_id IS NULL` |
| Count with zeros | `COUNT(o.order_id)` counts only matches, so customers without orders get `0` |
| `COUNT(*)` trap | `COUNT(*)` would give `1` for a customer with no orders (the NULL row is still a row) |
| Filter in `ON` vs `WHERE` | A condition on the right table in `WHERE` turns your LEFT JOIN back into an INNER JOIN! |
| `RIGHT JOIN` / `FULL JOIN` | Exist in SQLite 3.39+ and PostgreSQL; you can always rewrite a RIGHT JOIN as a LEFT JOIN by swapping tables |

### The ON vs WHERE trap (q8)

```sql
-- WRONG: customers with no 2026 orders disappear, because o.order_date is NULL for them
LEFT JOIN orders o ON o.customer_id = c.customer_id
WHERE o.order_date >= '2026-01-01'

-- RIGHT: the filter decides which orders match; every customer is kept
LEFT JOIN orders o ON o.customer_id = c.customer_id AND o.order_date >= '2026-01-01'
```

## Your tasks (in `queries.sql`)

1. **`q1_orders_per_customer`**: Show customer_id, first_name and orders (number of orders, 0 for customers who never ordered) for EVERY customer. Order by customer_id.  
   ↳ columns: `customer_id, first_name, orders` · rows: 60
2. **`q2_customers_without_orders`**: Show customer_id, first_name, last_name and signup_date of customers who never placed an order (LEFT JOIN + IS NULL, the "anti-join"). Order by customer_id.  
   ↳ columns: `customer_id, first_name, last_name, signup_date` · rows: 8
3. **`q3_never_sold_products`**: Show product_id and name of products that never appear in order_items. Order by product_id.  
   ↳ columns: `product_id, name` · rows: 2
4. **`q4_products_without_reviews`**: Show the name of products that have no review. Order by name.  
   ↳ columns: `name` · rows: 3
5. **`q5_orders_without_payment`**: Show order_id and status of orders that have no payment. Order by order_id.  
   ↳ columns: `order_id, status` · rows: 29
6. **`q6_products_per_category`**: Show category (name) and products (count) for EVERY category, including those with 0 products. Order by products descending, then category.  
   ↳ columns: `category, products` · rows: 14
7. **`q7_store_orders_per_employee`**: Show full_name and store_orders (orders they handled, 0 if none) for every employee. Order by store_orders descending, then full_name.  
   ↳ columns: `full_name, store_orders` · rows: 15
8. **`q8_orders_2026_per_customer`**: Show customer_id and orders_2026 (orders placed in 2026, 0 if none) for EVERY customer. Careful: the date condition belongs in the ON clause, not in WHERE. Order by customer_id.  
   ↳ columns: `customer_id, orders_2026` · rows: 60

## How to check your work

```bash
python run.py 12 q2_customers_without_orders
cd "Day12 - LEFT JOIN" && python -m pytest -v
```

<details>
<summary>💡 Hints</summary>

* In an anti-join, test a column that can never be NULL in a real match, usually the right table's primary key.
* `q6`: parent categories (Electronics, Home, ...) have no products of their own, so they should show `0`.

</details>

## Stretch goals ⭐

1. Try `q8` with the condition in `WHERE` and compare the row counts.
2. Find customers who left a review but never had a **delivered** order (data quality check!).

## Self-check questions

* Why does `COUNT(o.order_id)` give 0 but `COUNT(*)` gives 1 for a customer without orders?
* When would you prefer `NOT EXISTS` (Day 15) over the LEFT JOIN anti-join?
