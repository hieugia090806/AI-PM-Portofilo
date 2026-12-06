# Day 10: Sales Dashboard 📊 (Phase 1 milestone)

> **Phase 1: Basics** · ⏱️ 45 to 60 minutes

## What you will build

The management team of VinaShop wants a one page dashboard. Each query below produces one widget. You only need the tools from Days 01 to 09, combined.

| Widget | Query |
|--------|-------|
| KPI cards | `q1_order_kpis` |
| Revenue line chart | `q2_monthly_revenue_2026` |
| Channel pie chart | `q3_channel_mix` |
| Best sellers table | `q4_top5_products_by_revenue` |
| Rating bar chart | `q5_rating_distribution` |
| Quarterly trend | `q6_quarterly_orders` |
| Price band summary | `q7_price_band_summary` |

`q3` and `q5` use a tiny **subquery** `(SELECT COUNT(*) FROM orders)` to get the grand total; you will study subqueries properly on Day 15.

## Your tasks (in `queries.sql`)

1. **`q1_order_kpis`**: One row with total_orders, unique_customers and cancel_rate_pct (percentage of orders with status 'cancelled', rounded to 1 decimal).  
   ↳ columns: `total_orders, unique_customers, cancel_rate_pct` · rows: 1
2. **`q2_monthly_revenue_2026`**: For payments made in 2026, show month ('YYYY-MM' of paid_at), revenue (sum of amount) and avg_payment (rounded to 0 decimals). Order by month.  
   ↳ columns: `month, revenue, avg_payment` · rows: 6
3. **`q3_channel_mix`**: Per channel show orders and share_pct (orders of that channel as a percentage of all orders, 1 decimal). Use (SELECT COUNT(*) FROM orders) for the total. Order by orders descending.  
   ↳ columns: `channel, orders, share_pct` · rows: 3
4. **`q4_top5_products_by_revenue`**: From order_items show product_id, units (total quantity) and revenue (sum of quantity * unit_price * (1 - discount), rounded to 0 decimals) for the top 5 products by revenue.  
   ↳ columns: `product_id, units, revenue` · rows: 5
5. **`q5_rating_distribution`**: Show rating, reviews (count) and pct (share of all reviews, 1 decimal) for each rating. Order by rating descending.  
   ↳ columns: `rating, reviews, pct` · rows: 5
6. **`q6_quarterly_orders`**: For orders that were not cancelled show year (INTEGER), quarter (1-4, INTEGER) and orders. Quarter = (month + 2) / 3 with integer division. Order by year, quarter.  
   ↳ columns: `year, quarter, orders` · rows: 6
7. **`q7_price_band_summary`**: Group products into price_band ('budget' under 1,000,000, 'mid-range' under 10,000,000, else 'premium') and show price_band, products (count) and avg_price (0 decimals). Order by avg_price.  
   ↳ columns: `price_band, products, avg_price` · rows: 3

## How to check your work

```bash
python run.py 10
cd "Day10 - Sales Dashboard Milestone" && python -m pytest -v
```

<details>
<summary>💡 Hints</summary>

* `100.0 * part / total` keeps decimals; `100 * part / total` would be integer division.
* `GROUP BY price_band` can use the CASE alias in SQLite.

</details>

## Stretch goals ⭐

1. Copy the result of `q2` into Excel or Google Sheets and draw the revenue line chart.
2. Add a widget: average order value per channel (needs payments **and** orders: tomorrow's topic!).

## Phase 1 review ✅

You can now: select and alias columns, filter with `WHERE`, handle `NULL`, sort and paginate, compute expressions, use `CASE`, work with dates, aggregate, group and filter groups. That already covers most of what analysts do every day.
