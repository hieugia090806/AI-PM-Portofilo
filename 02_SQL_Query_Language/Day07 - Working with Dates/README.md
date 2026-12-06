# Day 07: Working with Dates 📅

> **Phase 1: Basics** · ⏱️ 45 minutes

## What you will learn

Almost every business and AI question has a time dimension: monthly revenue, days since last purchase, orders in the last 30 days. SQLite stores dates as ISO text (`'2026-06-30'`) and gives you functions to work with them.

## Concepts

| Concept | Example | Result |
|---------|---------|--------|
| Format a date | `strftime('%Y-%m', '2026-06-30')` | `'2026-06'` |
| Parts | `%Y` year, `%m` month, `%d` day, `%H` hour, `%w` weekday (0 = Sunday) | text! |
| Add / subtract | `date('2026-06-30', '+7 days')`, `'-1 month'`, `'start of month'` | `'2026-07-07'` |
| Days between | `julianday(b) - julianday(a)` | a real number |
| Date and time | `datetime('2026-06-30 14:05:00', '+2 hours')` | |
| Compare | ISO text compares correctly: `order_date >= '2026-06-01'` | |

`strftime` returns **text**. Compare with `'2025'`, not `2025`, or CAST it: `CAST(strftime('%H', paid_at) AS INTEGER)`.

> PostgreSQL uses different names (`DATE_TRUNC`, `EXTRACT`, `INTERVAL '7 days'`), but the ideas are identical.

## Your tasks (in `queries.sql`)

1. **`q1_order_month`**: For orders 1 to 10 show order_id, order_date and order_month in the format 'YYYY-MM'. Order by order_id.  
   ↳ columns: `order_id, order_date, order_month` · rows: 10
2. **`q2_signed_up_2025`**: Show customer_id and signup_date of customers who signed up in 2025. Order by signup_date, then customer_id.  
   ↳ columns: `customer_id, signup_date` · rows: 30
3. **`q3_days_since_signup`**: Show customer_id and days_since_signup (whole days from signup_date to 2026-06-30) for the 10 oldest accounts. Order by days_since_signup descending, then customer_id.  
   ↳ columns: `customer_id, days_since_signup` · rows: 10
4. **`q4_weekend_orders`**: Show order_id and order_date of orders from May 2026 that were placed on a Saturday or Sunday. strftime('%w', ...) gives '0' for Sunday ... '6' for Saturday. Order by order_id.  
   ↳ columns: `order_id, order_date` · rows: 9
5. **`q5_expected_delivery`**: Show order_id, order_date and expected_delivery (7 days after the order date) for 'shipped' orders. Order by order_id.  
   ↳ columns: `order_id, order_date, expected_delivery` · rows: 5
6. **`q6_payment_hour`**: Show payment_id, paid_at and pay_hour (the hour 0-23 as an INTEGER) for payments 1 to 10. Order by payment_id.  
   ↳ columns: `payment_id, paid_at, pay_hour` · rows: 10
7. **`q7_years_of_service`**: Show full_name, hire_date and years_of_service (whole years until 2026-06-30, use 365.25 days per year and CAST to INTEGER). Order by years_of_service descending, then full_name.  
   ↳ columns: `full_name, hire_date, years_of_service` · rows: 15
8. **`q8_last_30_days`**: Show order_id and order_date of orders in the last 30 days, i.e. on or after date('2026-06-30', '-30 days'). Order by order_date, then order_id.  
   ↳ columns: `order_id, order_date` · rows: 28

## How to check your work

```bash
python run.py 7 q4_weekend_orders
cd "Day07 - Working with Dates" && python -m pytest -v
```

<details>
<summary>💡 Hints</summary>

* `strftime('%w', d) IN ('0', '6')`: the values are text, so quote them.
* `julianday` returns days with decimals; `CAST(... AS INTEGER)` drops the decimals.

</details>

## Stretch goals ⭐

1. Show each customer's age at signup (signup year minus birth year).
2. Find the first day of the month for every order: `date(order_date, 'start of month')`.

## Self-check questions

* Why is storing dates as `'30/06/2026'` a bad idea in SQLite?
* What is the difference between `date('2026-01-31', '+1 month')` in SQLite and what a human expects? Try it!
