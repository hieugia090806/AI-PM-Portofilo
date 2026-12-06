# Day 02: Filtering with WHERE 🎯

> **Phase 1: Basics** · ⏱️ 45 minutes

## What you will learn

Real tables have thousands of rows; you almost never want all of them. `WHERE` keeps only the rows that match a condition.

## Concepts

| Concept | Example |
|---------|---------|
| Comparison | `=  <>  !=  <  <=  >  >=` |
| Text values use single quotes | `WHERE status = 'cancelled'` (double quotes are for names) |
| Combine conditions | `AND`, `OR`, `NOT`, and brackets `( )` to group |
| `IN` list | `WHERE channel IN ('web', 'app')` |
| `BETWEEN` (inclusive) | `WHERE price BETWEEN 100000 AND 500000` |
| `NOT IN`, `NOT BETWEEN` | the opposite |
| Dates as text | ISO dates `'2026-06-30'` sort and compare correctly as text |
| Number readability | SQL has no `_` in numbers: write `10000000` |

⚠️ `AND` is evaluated before `OR`. `a OR b AND c` means `a OR (b AND c)`. When in doubt, add brackets.

## Your tasks (in `queries.sql`)

1. **`q1_south_cities`**: Show name of the cities in the 'South' region.  
   ↳ columns: `name` · rows: 2
2. **`q2_expensive_products`**: Show name and price of products costing more than 10,000,000 VND.  
   ↳ columns: `name, price` · rows: 6
3. **`q3_cancelled_orders`**: Show order_id, customer_id and order_date of every cancelled order (status 'cancelled').  
   ↳ columns: `order_id, customer_id, order_date` · rows: 27
4. **`q4_cheap_books`**: Show name and price of products in category 10 or 11 (books) that cost less than 200,000 VND. Use IN.  
   ↳ columns: `name, price` · rows: 4
5. **`q5_june_online_orders`**: Show order_id, order_date and channel of orders placed in June 2026 (2026-06-01 to 2026-06-30) through the 'web' or 'app' channel. Use BETWEEN for the dates.  
   ↳ columns: `order_id, order_date, channel` · rows: 18
6. **`q6_open_orders`**: Show order_id and status of orders that are neither 'delivered' nor 'cancelled'. Use NOT IN.  
   ↳ columns: `order_id, status` · rows: 36
7. **`q7_mid_salaries`**: Show full_name and salary of employees earning between 15,000,000 and 40,000,000 VND (inclusive).  
   ↳ columns: `full_name, salary` · rows: 7
8. **`q8_out_of_stock_active`**: Show product_id and name of products that are active (is_active = 1) but have stock = 0.  
   ↳ columns: `product_id, name` · rows: 3

## How to check your work

```bash
python run.py 2 q5_june_online_orders
cd "Day02 - Filtering with WHERE" && python -m pytest -v
```

<details>
<summary>💡 Hints</summary>

* `BETWEEN '2026-06-01' AND '2026-06-30'` works because the dates are stored as `YYYY-MM-DD` text.
* Text comparison with `=` is case sensitive in SQLite: `'South'` is not `'south'`.

</details>

## Stretch goals ⭐

1. Find orders placed on a weekend (you will learn date functions on Day 07; try `strftime('%w', order_date)`).
2. Rewrite `q4` without `IN`, using `OR`. Which version is easier to read?

## Self-check questions

* What is the difference between `'South'` and `"South"` in SQL?
* Is `BETWEEN 15000000 AND 40000000` inclusive or exclusive at both ends?
