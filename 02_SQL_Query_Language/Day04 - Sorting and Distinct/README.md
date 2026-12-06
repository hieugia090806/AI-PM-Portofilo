# Day 04: Sorting and DISTINCT 🔢

> **Phase 1: Basics** · ⏱️ 45 minutes

## What you will learn

Tables have **no built-in order**. If the order of your result matters (a ranking, a report, page 2 of a list), you must say so with `ORDER BY`. You will also remove duplicates with `DISTINCT`.

## Concepts

| Concept | Example |
|---------|---------|
| Sort ascending (default) | `ORDER BY price` or `ORDER BY price ASC` |
| Sort descending | `ORDER BY price DESC` |
| Several sort keys | `ORDER BY last_name, first_name` (second key breaks ties) |
| Top N | `ORDER BY price DESC LIMIT 3` |
| Pagination | `LIMIT 10 OFFSET 20` = rows 21 to 30 |
| Remove duplicates | `SELECT DISTINCT status FROM orders` |
| Where do NULLs go? | SQLite puts `NULL` **first** when ascending |
| Sorting by an expression | `ORDER BY birth_year IS NULL` (false = 0 sorts before true = 1) |

The order of clauses is always: `SELECT ... FROM ... WHERE ... ORDER BY ... LIMIT ... OFFSET ...`

## Your tasks (in `queries.sql`)

1. **`q1_price_high_to_low`**: Show name and price of all products, most expensive first. For equal prices, sort by name A to Z.  
   ↳ columns: `name, price` · rows: 36
2. **`q2_top3_expensive`**: Show name and price of the 3 most expensive products.  
   ↳ columns: `name, price` · rows: 3
3. **`q3_customer_directory`**: Show last_name and first_name of every customer, sorted by last_name then first_name (A to Z).  
   ↳ columns: `last_name, first_name` · rows: 60
4. **`q4_order_statuses`**: Show each different order status once, as the column status, sorted A to Z.  
   ↳ columns: `status` · rows: 5
5. **`q5_customer_cities`**: Show each different city_id that appears in customers, sorted ascending.  
   ↳ columns: `city_id` · rows: 7
6. **`q6_products_page_2`**: Pagination: products are shown 10 per page, ordered by product_id. Show product_id and name for page 2 (rows 11 to 20). Use LIMIT and OFFSET.  
   ↳ columns: `product_id, name` · rows: 10
7. **`q7_newest_customers`**: Show customer_id and signup_date of the 5 most recent signups (ties: smaller customer_id first).  
   ↳ columns: `customer_id, signup_date` · rows: 5
8. **`q8_birth_year_nulls_last`**: Show customer_id and birth_year of all customers, oldest first (smallest birth_year), with unknown birth years (NULL) at the END. Ties: customer_id ascending.  
   ↳ columns: `customer_id, birth_year` · rows: 60

The tests check row order for every query that has an `ORDER BY`, so tie-breaking rules matter.

## How to check your work

```bash
python run.py 4 q8_birth_year_nulls_last
cd "Day04 - Sorting and Distinct" && python -m pytest -v
```

<details>
<summary>💡 Hints</summary>

* Page `p` with page size `n` is `LIMIT n OFFSET (p - 1) * n`.
* `ORDER BY birth_year IS NULL, birth_year` first separates known and unknown years, then sorts the known ones.
* Newer SQLite (3.30+) also supports `ORDER BY birth_year NULLS LAST`. PostgreSQL does too.

</details>

## Stretch goals ⭐

1. Show the 2nd most expensive product only (`LIMIT 1 OFFSET 1`). What goes wrong if two products share the top price?
2. `SELECT DISTINCT channel, status FROM orders`: how many combinations exist?

## Self-check questions

* Why is `LIMIT` without `ORDER BY` a bug in a report?
* Why does `OFFSET` become slow for page 10,000 of a huge table? (Search "keyset pagination".)
