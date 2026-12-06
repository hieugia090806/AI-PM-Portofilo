# Day 01: First Queries 🔍

> **Phase 1: Basics** · ⏱️ 45 minutes

## What you will learn

Today you meet the **VinaShop** database (a fictional Vietnamese online store) and write your first `SELECT` statements: choosing columns, renaming them and doing simple maths.

Before you start, explore the database for 5 minutes:

```bash
python run.py tables                      # every table, its columns and row count
python run.py sql "SELECT * FROM products LIMIT 5"
```

Also read [`data/SCHEMA.md`](../data/SCHEMA.md): it explains every table and how they connect.

## Concepts

| Concept | Example |
|---------|---------|
| `SELECT ... FROM ...` | `SELECT name, price FROM products;` |
| All columns | `SELECT * FROM cities;` (fine for exploring, avoid in real code) |
| Column alias | `SELECT price AS price_vnd FROM products;` |
| Arithmetic | `SELECT price / 25000.0 FROM products;` |
| Integer vs real division | `7 / 2` is `3`, but `7 / 2.0` is `3.5` |
| `LIMIT` | `SELECT * FROM orders LIMIT 5;` |
| Statement end | Finish each statement with `;` |
| Comments | `-- this is a comment` |

SQL keywords are not case sensitive (`select` works), but writing them in CAPITALS makes queries easier to read.

## Your tasks (in `queries.sql`)

1. **`q1_all_cities`**: Show every column of every row in the cities table.  
   ↳ columns: `city_id, name, region` · rows: 7
2. **`q2_product_prices`**: Show the name and price of every product.  
   ↳ columns: `name, price` · rows: 36
3. **`q3_customer_contacts`**: Show first_name, last_name and email of every customer.  
   ↳ columns: `first_name, last_name, email` · rows: 60
4. **`q4_aliases`**: Show product names and prices, renamed to the columns product and price_vnd.  
   ↳ columns: `product, price_vnd` · rows: 36
5. **`q5_price_in_usd`**: Show each product's name, price, and its price in US dollars as price_usd (1 USD = 25,000 VND). Divide by 25000.0 (with .0!) to get decimals.  
   ↳ columns: `name, price, price_usd` · rows: 36
6. **`q6_first_five_employees`**: Show the full_name and title of 5 employees using LIMIT.  
   ↳ columns: `full_name, title` · rows: 5

The `↳` line under each task shows the exact columns and number of rows the test expects.

## How to check your work

```bash
python run.py 1 q2_product_prices        # from the top folder: see your output
cd "Day01 - First Queries"
python -m pytest -v                      # grade all tasks
```

<details>
<summary>💡 Hints</summary>

* Column names in the result come from the alias after `AS`, so spelling matters.
* If `price_usd` shows whole numbers only, you divided by `25000` instead of `25000.0`.

</details>

## Stretch goals ⭐

1. Show each product's price with 10% VAT added, as `price_with_vat`.
2. What happens if you `SELECT 1 + 1;` without any `FROM`? Try it.

## Self-check questions

* Why is `SELECT *` discouraged in production code?
* Without `ORDER BY`, does `LIMIT 5` always return the same 5 rows? (You will find out on Day 04.)
