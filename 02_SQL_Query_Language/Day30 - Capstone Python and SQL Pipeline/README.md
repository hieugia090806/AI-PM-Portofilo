# Day 30: Capstone, Python + SQL Pipeline 🎓🚀

> **Phase 3: Advanced** · ⏱️ 2 to 3 hours (use the Python and SQL slots of the same day)

## What you will build

VinaShop also sells on a marketplace, which exports orders as a **messy CSV**: mixed date formats, prices like `1.290.000đ` or `"1,290,000 VND"`, provinces spelled `TP. HCM` / `HCMC` / `Ho Chi Minh`, upper case emails with spaces, and a few broken rows. You will build the pipeline every data team has:

```
data/marketplace_orders.csv ──► clean (Python) ──► load (SQLite) ──► analyse (SQL) ──► output/report.md + CSV
```

This day joins your two tracks: Python Days 11 (files), 12 (exceptions), 19 (datetime) and 22 (sqlite3), with SQL Days 08 to 10 (aggregation) and 25 (transactions).

## Files

| File | What you do |
|------|-------------|
| `pipeline.py` | the Python part: parsing, cleaning, loading, reporting (TODOs) |
| `queries.sql` | the SQL part: 5 named analysis queries (TODOs) |
| `data/marketplace_orders.csv` | the raw export (given, do not edit) |
| `expected.json` | the correct query results (used by the tests) |

## Your tasks

**Python (`pipeline.py`), in this order:**

1. `parse_vnd`, `parse_date`, `normalise_province`: small cleaning functions that raise `ValueError` on bad input.
2. `clean_row`: combine them into one tuple in the table's column order.
3. `load_csv`: read the CSV, skip invalid rows (count them), insert the rest with **one** `executemany` and `?` placeholders inside `with conn:` so the load is all-or-nothing.
4. `run_named_query`: run a block from `queries.sql` by name (reuse `sqlcheck.load_queries`).
5. `to_markdown_table`, `export_csv`, `build_report`: turn results into a Markdown report and a CSV file.

**SQL (`queries.sql`):**

1. **`kpis`**: One row: orders (all loaded orders), completed_orders, revenue, buyers (distinct buyer_email among completed orders) and avg_order_value (revenue / completed_orders, 0 decimals).
2. **`revenue_by_province`**: province, orders (completed) and revenue. Order by revenue descending.
3. **`top_products`**: product_name, units and revenue of the 5 best products by revenue (completed orders). Ties: product_name.
4. **`problem_rate_by_province`**: province, orders (all), problem_orders (cancelled or returned) and problem_rate_pct (1 decimal). Order by problem_rate_pct descending, then province.
5. **`daily_revenue`**: order_date and revenue (completed orders) for every day that has completed orders. Order by order_date.

## How to check your work

```bash
cd "Day30 - Capstone Python and SQL Pipeline"
python -m pytest -v -k "parse or clean or normalise"     # start with the cleaning tests
python -m pytest -v                                      # everything
python pipeline.py                                       # then open output/report.md
```

The SQL tests run on the data **your** `load_csv` loaded, so finish the Python part first (until then those tests show as errors).

<details>
<summary>💡 Hints</summary>

* `parse_vnd`: lower case first, then remove `"vnd"`, `"đ"`, `"."`, `","` and spaces; `"".isdigit()` is `False`, which handles empty strings.
* `datetime.strptime("31/02/2026", "%d/%m/%Y")` raises `ValueError` by itself, which is exactly what you want.
* Never build SQL with f-strings from CSV data: always `?` placeholders (SQL injection, Python Day 22).
* `COUNT(DISTINCT CASE WHEN status = 'completed' THEN buyer_email END)` counts distinct buyers of completed orders only.

</details>

## Stretch goals ⭐

1. Add a `--csv PATH` command line option with `argparse` (Python Day 21).
2. Save the database to `output/marketplace.db` and open it in DB Browser for SQLite.
3. Plot `daily_revenue` with matplotlib and embed the PNG in the report.
4. Push this project to GitHub with a short README: it is a real portfolio piece showing Python, SQL and data cleaning together.

## Course review 🏁

You went from `SELECT *` to window functions, recursive CTEs, schema design, triggers, analytics patterns, ML feature engineering and a full Python + SQL pipeline. Next steps: try the same queries in **PostgreSQL** (via Docker or a free Supabase/Neon database), then learn **pandas** and **dbt**.
