# Day 13: Multi-Table Joins 🕸️

> **Phase 2: Intermediate** · ⏱️ 45 to 60 minutes

## What you will learn

Business questions usually cross 3 to 5 tables. "Revenue per region" needs payments → orders → customers → cities. Today you chain joins and join the **same table twice**.

## Concepts

| Concept | Example |
|---------|---------|
| Chain of joins | `FROM a JOIN b ON ... JOIN c ON ... JOIN d ON ...` |
| Follow the foreign keys | Draw the path first: which column links each pair of tables? |
| Same table twice | `JOIN categories child ON ... JOIN categories parent ON parent.category_id = child.parent_id` |
| Different aliases are required | `child` and `parent` are two "copies" of `categories` |
| Group by the key | `GROUP BY cu.customer_id` is safer than grouping by a name (names can repeat) |

### Join path cheat sheet

```
cities ─< customers ─< orders ─< order_items >─ products >─ categories ─(parent)─ categories
                          │   └─< payments
employees ────────────────┘ (store orders)          reviews >─ products, customers
```

`─<` means "one to many".

## Your tasks (in `queries.sql`)

1. **`q1_order_details`**: For orders 1 to 3 show order_id, customer (first_name || ' ' || last_name), product (name), category (name) and quantity. Order by order_id, product.  
   ↳ columns: `order_id, customer, product, category, quantity` · rows: 4
2. **`q2_revenue_by_category`**: For orders that are not cancelled or returned, show category (name) and revenue (rounded to 0 decimals). Order by revenue descending.  
   ↳ columns: `category, revenue` · rows: 10
3. **`q3_revenue_by_parent_category`**: Same revenue rule as q2, but grouped by the PARENT category (Electronics, Home, Books, Fashion). Join categories twice: once for the product's category, once for its parent. Show parent_category and revenue. Note: 'Gaming Accessories' sits under 'Accessories'; for this task use the direct parent only. Order by revenue descending.  
   ↳ columns: `parent_category, revenue` · rows: 5
4. **`q4_revenue_by_region`**: Show region and revenue (sum of payments.amount) using payments -> orders -> customers -> cities. Order by revenue descending.  
   ↳ columns: `region, revenue` · rows: 3
5. **`q5_top_customers`**: Show customer_id, customer (full name), city and total_spent (sum of payments.amount) for the top 5 customers by total_spent.  
   ↳ columns: `customer_id, customer, city, total_spent` · rows: 5
6. **`q6_sales_rep_revenue`**: For every employee who handled store orders show sales_rep (full_name), office (city name of the employee), orders (number of paid store orders) and revenue (sum of payments.amount). Order by revenue descending.  
   ↳ columns: `sales_rep, office, orders, revenue` · rows: 7
7. **`q7_rating_by_category`**: Show category (name), avg_rating (2 decimals) and reviews (count) for categories with at least 5 reviews. Order by avg_rating descending, then category.  
   ↳ columns: `category, avg_rating, reviews` · rows: 10

## How to check your work

```bash
python run.py 13 q4_revenue_by_region
cd "Day13 - Multi-Table Joins" && python -m pytest -v
```

<details>
<summary>💡 Hints</summary>

* Build big joins step by step: run with 2 tables, check the rows, add the next table.
* Joining `order_items` multiplies rows (one per line). Never `SUM(payments.amount)` in the same query as `order_items`, or each payment is counted once per line! That is why q2 and q4 use different tables for "revenue".

</details>

## Stretch goals ⭐

1. Revenue by region **and** parent category (a small pivot table).
2. Which sales rep sells the most Electronics?

## Self-check questions

* Why would joining payments and order_items in the same query inflate revenue? (Search "join fan-out".)
* Why is it safer to `GROUP BY customer_id` than `GROUP BY first_name, last_name`?
