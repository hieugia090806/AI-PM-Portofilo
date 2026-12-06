# Day 18: Sales Report 📊 (Phase 2 milestone)

> **Phase 2: pandas Foundations** · ⏱️ 60 to 90 minutes

## What you will build

The same management questions you answered in SQL (Days 10 and 20), now in pandas: KPIs, monthly revenue, best sellers, a **Customer 360** table and a city leaderboard, written out as a Markdown report. Compare your numbers with your SQL answers: they should match!

## The strategy (same as SQL Day 20)

1. Aggregate each fact table **separately** (`groupby` per table).
2. Start from the table with all the rows you want (`customers`) and **left-merge** each aggregate.
3. Fill the gaps (`fillna(0)`) only where "nothing" really means zero.

## Concepts you will combine

`groupby().agg(...)` (Day 15), `merge` (Day 16), `.dt.strftime` (Day 14), `assign`, `nlargest`, `fillna`, `astype`, `to_markdown`.

## Your tasks (in `sales_report.py`)

1. `kpis(orders, payments)`
2. `monthly_revenue(payments)`
3. `top_products(order_items, orders, products, n=5)`
4. `customer_360(customers, orders, payments, reviews)`: all 60 customers, even those without orders. The test double-checks every row with a separate, slower computation.
5. `city_leaderboard(c360, customers, cities)`
6. `write_report(kpi, monthly, top, path)`

## How to check your work

```bash
cd "Day18 - Sales Report Milestone"
python -m pytest -v
python sales_report.py        # writes sales_report.md next to the script
```

`to_markdown()` needs the `tabulate` package (`pip install tabulate`); without it the report falls back to plain text tables.

<details>
<summary>💡 Hints</summary>

* `customers[["customer_id"]].merge(..., how="left")` keeps all 60 customers.
* An aggregation with a lambda: `buyers=("total_spent", lambda s: (s > 0).sum())`.

</details>

## Stretch goals ⭐

1. Add a chart: `monthly["revenue"].plot()` saved with `plt.savefig("revenue.png")` and embedded in the Markdown.
2. Rebuild SQL Day 20's `q4_sales_rep_performance` in pandas.

## Phase 2 review ✅

You can now load, inspect, clean, filter, transform, group, join and reshape data with pandas, and you can translate any SQL query you know into pandas. That covers most day-to-day data work.
