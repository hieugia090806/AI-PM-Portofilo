# Day 11: INNER JOIN 🔗

> **Phase 2: Intermediate** · ⏱️ 45 minutes

## What you will learn

Real databases split data into many tables (Day 26 explains why). A **JOIN** puts them back together: orders with customer names, products with category names. This is the single most important SQL skill after `SELECT`.

## Concepts

| Concept | Example |
|---------|---------|
| Join two tables | `FROM orders o JOIN customers c ON c.customer_id = o.customer_id` |
| Table aliases | `orders AS o` (or just `orders o`) keeps queries short |
| Qualified columns | `o.order_id`, `c.first_name`: needed when two tables share a column name |
| `INNER JOIN` = `JOIN` | keeps only rows that **match on both sides** |
| Join + filter + group | joins happen first (`FROM`), then `WHERE`, `GROUP BY` ... |

```
orders                    customers
order_id  customer_id     customer_id  first_name
1         12        ───►  12           Lan
2         40        ───►  40           Minh
```

Look at [`data/SCHEMA.md`](../data/SCHEMA.md) to see which columns connect which tables (the foreign keys).

## Your tasks (in `queries.sql`)

1. **`q1_orders_with_customer`**: For orders 1 to 10 show order_id, order_date, first_name and last_name of the customer. Order by order_id.  
   ↳ columns: `order_id, order_date, first_name, last_name` · rows: 10
2. **`q2_products_with_category`**: Show product (product name) and category (category name) for every product. Order by category, then product.  
   ↳ columns: `product, category` · rows: 36
3. **`q3_central_customers`**: Show first_name, last_name, city (city name) for customers living in the 'Central' region. Order by city, last_name, first_name.  
   ↳ columns: `first_name, last_name, city` · rows: 17
4. **`q4_order_lines`**: For orders 1 to 3 show order_id, product (name), quantity and unit_price. Order by order_id, product.  
   ↳ columns: `order_id, product, quantity, unit_price` · rows: 4
5. **`q5_store_orders_with_rep`**: For store orders placed in June 2026 show order_id, order_date and sales_rep (employee full_name). Order by order_id.  
   ↳ columns: `order_id, order_date, sales_rep` · rows: 9
6. **`q6_revenue_by_channel`**: Join payments to orders and show channel, payments (count) and revenue (sum of amount). Order by revenue descending.  
   ↳ columns: `channel, payments, revenue` · rows: 3
7. **`q7_one_star_reviews`**: Show product (name), rating, comment and created_at of every 1 star review. Order by created_at, then product.  
   ↳ columns: `product, rating, comment, created_at` · rows: 7

## How to check your work

```bash
python run.py 11 q1_orders_with_customer
cd "Day11 - INNER JOIN" && python -m pytest -v
```

<details>
<summary>💡 Hints</summary>

* `q5`: only store orders have an `employee_id`; the INNER JOIN automatically drops online orders (their `employee_id` is NULL).
* "ambiguous column name" means two joined tables have that column: add the alias prefix.

</details>

## Stretch goals ⭐

1. Show every payment with the customer's full name (payments → orders → customers: two joins!).
2. Count how many store orders each city's customers placed.

## Self-check questions

* What happens to orders whose `customer_id` does not exist in `customers` when you INNER JOIN?
* Why is `q5`'s result smaller than "all orders in June"?
