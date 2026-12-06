# Day 03: Patterns and NULL 🕳️

> **Phase 1: Basics** · ⏱️ 45 minutes

## What you will learn

How to search text with patterns, and how to deal with **missing data** (`NULL`), which is everywhere in real datasets and a big topic in data cleaning for AI.

## Concepts

| Concept | Example |
|---------|---------|
| `LIKE` with `%` (any characters) | `email LIKE '%@gmail.com'` |
| `LIKE` with `_` (exactly one character) | `phone LIKE '09________'` |
| Case | In SQLite, `LIKE` ignores case for A to Z |
| `NULL` means "unknown" | It is not `0` and not `''` |
| `IS NULL` / `IS NOT NULL` | `WHERE email IS NULL` |
| `= NULL` never works | `NULL = NULL` is not true, it is `NULL`! |
| `COALESCE(a, b, c)` | The first value that is not `NULL` |
| `IFNULL(a, b)` | SQLite shortcut for two values |

### The three-valued logic trap

Any comparison with `NULL` gives `NULL` (unknown), and `WHERE` only keeps rows where the condition is **true**. So `WHERE birth_year > 1990` silently drops customers with no birth year, and so does `WHERE birth_year <= 1990`. Together they do **not** cover every row!

## Your tasks (in `queries.sql`)

1. **`q1_gmail_users`**: Show first_name, last_name and email of customers whose email ends with '@gmail.com'.  
   ↳ columns: `first_name, last_name, email` · rows: 17
2. **`q2_last_name_t`**: Show customer_id and last_name of customers whose last name starts with 'T'.  
   ↳ columns: `customer_id, last_name` · rows: 8
3. **`q3_book_in_name`**: Show the name of products whose name contains the word 'book' anywhere (any case).  
   ↳ columns: `name` · rows: 3
4. **`q4_missing_email`**: Show customer_id and first_name of customers with no email (NULL).  
   ↳ columns: `customer_id, first_name` · rows: 4
5. **`q5_incomplete_contact`**: Show customer_id, email and phone of customers missing an email OR a phone.  
   ↳ columns: `customer_id, email, phone` · rows: 9
6. **`q6_best_contact`**: Show customer_id and a column contact holding the email, or the phone if there is no email, or the text 'no contact' if both are missing. Use COALESCE.  
   ↳ columns: `customer_id, contact` · rows: 60
7. **`q7_top_categories`**: Show category_id and name of the top level categories (no parent).  
   ↳ columns: `category_id, name` · rows: 4
8. **`q8_silent_bad_reviews`**: Show review_id, product_id and rating of reviews rated 2 or lower that have no comment.  
   ↳ columns: `review_id, product_id, rating` · rows: 3

## How to check your work

```bash
python run.py 3 q6_best_contact
cd "Day03 - Patterns and NULL" && python -m pytest -v
```

<details>
<summary>💡 Hints</summary>

* `'%book%'` also matches "Bookshelf". That is correct here: the task asks for the letters b-o-o-k anywhere.
* `COALESCE` takes as many arguments as you want.

</details>

## Stretch goals ⭐

1. Count how many customers have a birth year: `SELECT COUNT(birth_year) FROM customers;` vs `COUNT(*)`. Why are they different?
2. Find phone numbers that do **not** start with `09`.

## Self-check questions

* Why does `WHERE email = NULL` return nothing?
* In AI datasets, what are two ways to handle missing values? Which SQL function helps with one of them?
