# Day 05: Expressions and Functions 🧮

> **Phase 1: Basics** · ⏱️ 45 minutes

## What you will learn

SQL can calculate new columns on the fly: profits, percentages, cleaned text. This is the first step of **feature engineering**, turning raw columns into useful signals.

## Concepts

| Concept | Example |
|---------|---------|
| Arithmetic | `price - cost`, `price * 0.85` |
| Rounding | `ROUND(3.14159, 2)` gives `3.14` |
| Text joining | `first_name || ' ' || last_name` (PostgreSQL also has `CONCAT`) |
| Upper / lower case | `UPPER(x)`, `LOWER(x)` |
| Length | `LENGTH(name)` |
| Substring | `SUBSTR(text, start, length)` (start counts from 1!) |
| Find position | `INSTR(email, '@')` |
| Replace / trim | `REPLACE(x, 'a', 'b')`, `TRIM(x)` |
| Change type | `CAST(x AS INTEGER)`, `CAST(x AS TEXT)`, `CAST(x AS REAL)` |
| Use an alias in ORDER BY | `ORDER BY margin_pct DESC` (allowed in ORDER BY, but **not** in WHERE) |

## Your tasks (in `queries.sql`)

1. **`q1_profit_margin`**: For every product show name, price, cost, profit (price - cost) and margin_pct (profit as a percentage of price, rounded to 1 decimal). Order by margin_pct descending, then name.  
   ↳ columns: `name, price, cost, profit, margin_pct` · rows: 36
2. **`q2_full_names`**: Show customer_id, full_name (first_name + ' ' + last_name) and last_name_upper (last name in capitals) for customers in city 3. Order by customer_id.  
   ↳ columns: `customer_id, full_name, last_name_upper` · rows: 13
3. **`q3_email_domain`**: Show customer_id and domain (the part of the email after '@') for customers that have an email. Order by customer_id. Use SUBSTR and INSTR.  
   ↳ columns: `customer_id, domain` · rows: 56
4. **`q4_longest_names`**: Show name and name_length of the 5 products with the longest names (ties: name A to Z).  
   ↳ columns: `name, name_length` · rows: 5
5. **`q5_price_in_millions`**: Show name and price_million (price in millions of VND, rounded to 2 decimals) for products in category 6. Order by price_million descending.  
   ↳ columns: `name, price_million` · rows: 4
6. **`q6_line_totals`**: For order_items of orders 1 to 5, show order_id, product_id, quantity and line_total = quantity * unit_price * (1 - discount), rounded to 0 decimals. Order by order_id, product_id.  
   ↳ columns: `order_id, product_id, quantity, line_total` · rows: 7
7. **`q7_pretty_phone`**: Show customer_id and pretty_phone, the phone formatted as '0912 345 678' (4, 3, 3 digits), for customers with a phone. Order by customer_id.  
   ↳ columns: `customer_id, pretty_phone` · rows: 55
8. **`q8_sale_price`**: Black Friday: show name, price and sale_price (price minus 15%, as a whole INTEGER number using CAST) for products in category 7. Order by product_id.  
   ↳ columns: `name, price, sale_price` · rows: 4

## How to check your work

```bash
python run.py 5 q1_profit_margin
cd "Day05 - Expressions and Functions" && python -m pytest -v
```

<details>
<summary>💡 Hints</summary>

* Multiply by `100.0` before dividing, otherwise integer division gives `0`.
* The domain starts one character after the `@`: `INSTR(email, '@') + 1`.
* `CAST(8.9 AS INTEGER)` gives `8`: it cuts the decimals, it does not round.

</details>

## Stretch goals ⭐

1. Build a "username" from the email: everything before the `@`.
2. Show each employee's yearly salary in millions, formatted as text like `'216.0M'` using `printf('%.1fM', ...)`.

## Self-check questions

* Why can you use an alias in `ORDER BY` but not in `WHERE`? (Think about the order SQL runs the clauses.)
* What is the difference between `ROUND(x)` and `CAST(x AS INTEGER)`?
