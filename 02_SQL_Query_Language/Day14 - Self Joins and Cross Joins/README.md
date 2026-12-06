# Day 14: Self Joins and Cross Joins 🪞

> **Phase 2: Intermediate** · ⏱️ 45 minutes

## What you will learn

A table can be joined to **itself**: employees to their managers, categories to their parents, products to similar products. And a `CROSS JOIN` builds every combination of two lists, which is perfect for "show zero rows too" reports.

## Concepts

| Concept | Example |
|---------|---------|
| Self join | `FROM employees e JOIN employees m ON m.employee_id = e.manager_id` |
| Keep the top of the tree | use `LEFT JOIN` so the CEO (no manager) stays |
| Pairs without duplicates | `a.product_id < b.product_id` (avoids `(A,B)` and `(B,A)` and `(A,A)`) |
| `CROSS JOIN` | every row of A with every row of B: 7 cities × 3 channels = 21 rows |
| Grid + LEFT JOIN | the classic way to include combinations with zero data |

⚠️ A CROSS JOIN of two big tables explodes: 1,000,000 × 1,000,000 rows. Only cross join small lists.

## Your tasks (in `queries.sql`)

1. **`q1_employee_manager`**: Show employee (full_name) and manager (their manager's full_name, NULL for the CEO) for every employee. Order by the employee's employee_id.  
   ↳ columns: `employee, manager` · rows: 15
2. **`q2_team_sizes`**: Show manager (full_name) and direct_reports (count) for every employee who manages someone. Order by direct_reports descending, then manager.  
   ↳ columns: `manager, direct_reports` · rows: 6
3. **`q3_salary_gap`**: Show employee, manager and salary_gap (manager salary - employee salary) for the 5 biggest gaps. Ties: employee A to Z.  
   ↳ columns: `employee, manager, salary_gap` · rows: 5
4. **`q4_similar_products`**: Find pairs of products in the same category whose prices differ by at most 300,000 VND. Show product_a, product_b (each pair once: a.product_id < b.product_id) and price_diff (absolute). Order by product_a, product_b.  
   ↳ columns: `product_a, product_b, price_diff` · rows: 16
5. **`q5_category_tree`**: Show category and parent (parent category name, NULL for top level) for every category. Order by category_id.  
   ↳ columns: `category, parent` · rows: 14
6. **`q6_city_channel_grid`**: Build every combination of city name and sales channel ('web', 'app', 'store') with CROSS JOIN. Use (SELECT DISTINCT channel FROM orders) as the second table. Show city and channel. Order by city, channel.  
   ↳ columns: `city, channel` · rows: 21
7. **`q7_city_channel_orders`**: Using the grid from q6, show city, channel and orders (number of orders by customers of that city through that channel, 0 if none). Order by city, channel.  
   ↳ columns: `city, channel, orders` · rows: 21

## How to check your work

```bash
python run.py 14 q1_employee_manager
cd "Day14 - Self Joins and Cross Joins" && python -m pytest -v
```

<details>
<summary>💡 Hints</summary>

* In a self join, name the aliases after their **role** (`e` employee, `m` manager), not `a`/`b`.
* `q7`: start from the grid, then LEFT JOIN customers, then LEFT JOIN orders with the channel condition in `ON`.

</details>

## Stretch goals ⭐

1. Show each employee with their manager **and** their manager's manager (three copies of `employees`).
2. Find customers who live in the same city and share a last name.

## Self-check questions

* Why does `a.product_id < b.product_id` remove both duplicate pairs and self-pairs?
* How many rows does `SELECT * FROM products CROSS JOIN customers` return?
