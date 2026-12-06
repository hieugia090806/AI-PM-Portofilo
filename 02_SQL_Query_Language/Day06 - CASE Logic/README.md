# Day 06: CASE Logic 🔀

> **Phase 1: Basics** · ⏱️ 45 minutes

## What you will learn

`CASE` is SQL's `if / elif / else`. You will use it to label rows, bucket numbers into groups (binning, a classic feature engineering step) and create custom sort orders.

## Concepts

| Concept | Example |
|---------|---------|
| Searched CASE | `CASE WHEN price < 1000000 THEN 'budget' WHEN ... ELSE 'premium' END` |
| Simple CASE | `CASE rating WHEN 5 THEN 'excellent' WHEN 4 THEN 'good' ELSE 'poor' END` |
| First match wins | Order the `WHEN`s from most specific to least |
| No `ELSE` | Returns `NULL` when nothing matches |
| `IIF(cond, a, b)` | SQLite shortcut for a two-way CASE |
| CASE in ORDER BY | Custom sort order |
| Booleans are numbers | `email LIKE '%x'` is `1` or `0` (or NULL) |

## Your tasks (in `queries.sql`)

1. **`q1_price_band`**: Show name, price and price_band: 'budget' (under 1,000,000), 'mid-range' (under 10,000,000) or 'premium'. Order by product_id.  
   ↳ columns: `name, price, price_band` · rows: 36
2. **`q2_age_group`**: Show customer_id, birth_year and age_group. Age = 2026 - birth_year. 'unknown' if birth_year is NULL, 'under 25', '25-39', otherwise '40+'. Order by customer_id.  
   ↳ columns: `customer_id, birth_year, age_group` · rows: 60
3. **`q3_stock_status`**: Show name, stock and stock_status: 'discontinued' if is_active = 0, else 'out of stock' if stock = 0, else 'low' if stock < 10, else 'ok'. Order by product_id.  
   ↳ columns: `name, stock, stock_status` · rows: 36
4. **`q4_shipping_label`**: For orders 1 to 10 show order_id, shipping_fee and shipping: 'free' when the fee is 0, else 'paid'. Use IIF. Order by order_id.  
   ↳ columns: `order_id, shipping_fee, shipping` · rows: 10
5. **`q5_rating_label`**: Show review_id, rating and label for reviews of product 2, using the "simple CASE" form (CASE rating WHEN 5 THEN ...): 5 'excellent', 4 'good', 3 'average', anything else 'poor'. Order by review_id.  
   ↳ columns: `review_id, rating, label` · rows: 6
6. **`q6_custom_status_order`**: Show order_id and status of orders from June 2026 sorted in business order: pending, shipped, delivered, returned, cancelled; ties by order_id. Use CASE inside ORDER BY.  
   ↳ columns: `order_id, status` · rows: 27
7. **`q7_student_flag`**: Show customer_id and is_student: 1 if the email ends with '@swin.edu.au', otherwise 0 (including customers without email). Order by customer_id.  
   ↳ columns: `customer_id, is_student` · rows: 60

## How to check your work

```bash
python run.py 6 q2_age_group
cd "Day06 - CASE Logic" && python -m pytest -v
```

<details>
<summary>💡 Hints</summary>

* Always handle `NULL` first in a CASE, because `NULL < 25` is not true.
* `q7`: `email LIKE ...` is `NULL` when email is NULL, so a CASE with `ELSE 0` is the safe way.

</details>

## Stretch goals ⭐

1. Bucket `orders.shipping_fee` and count how many orders fall into each bucket (you need Day 09's `GROUP BY`).
2. Turn `status` into a one-hot encoding: columns `is_delivered`, `is_cancelled`, `is_returned` with 0/1 values. This is exactly how categorical features are prepared for ML models.

## Self-check questions

* What does a CASE return if no `WHEN` matches and there is no `ELSE`?
* Why must `WHEN price < 1000000` come before `WHEN price < 10000000`?
