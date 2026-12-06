# Day 17: Reshaping Data 🔄

> **Phase 2: pandas Foundations** · ⏱️ 45 minutes

## What you will learn

The same data can be **long** (one row per observation) or **wide** (one column per category). Reports and Excel like wide; databases, plotting libraries and ML pipelines like long. Today you move between the two.

```
LONG                               WIDE
month    channel  orders           month    app  store  web
2026-05  app      7          ⇄     2026-05    7      4    6
2026-05  store    4                2026-06   11      3    8
2026-05  web      6
```

## Concepts

| Concept | Example |
|---------|---------|
| Long → wide with aggregation | `df.pivot_table(index="month", columns="channel", values="order_id", aggfunc="count", fill_value=0)` |
| Long → wide, no aggregation | `df.pivot(index="student", columns="unit", values="score")` |
| Wide → long | `df.melt(id_vars="student", var_name="unit", value_name="score")` |
| Frequency table | `pd.crosstab(df.channel, df.status)`, `normalize="index"` for row shares |
| Totals | `pivot_table(..., margins=True, margins_name="All")` |
| Columns ↔ inner index level | `.stack()`, `.unstack()` |

### SQL ↔ pandas

SQL has no built-in `PIVOT` in SQLite: you wrote `SUM(channel = 'web') AS web_orders` by hand on SQL Day 29. In pandas it is one `pivot_table` call.

## Your tasks (in `reshaping.py`)

1. `monthly_channel_pivot` 2. `pivot_to_long` 3. `status_by_channel_pct` (`crosstab`)
4. `region_method_revenue` (with totals) 5. `wide_scores_to_long` 6. `long_scores_to_wide` 7. `stacked_counts`

## How to check your work

```bash
cd "Day17 - Reshaping Data"
python -m pytest -v
```

<details>
<summary>💡 Hints</summary>

* `pivot` fails if an index/column pair appears twice; `pivot_table` aggregates duplicates instead.
* `melt` needs the identifier column(s) in `id_vars`; everything else becomes rows.

</details>

## Stretch goals ⭐

1. Plot `monthly_channel_pivot` with `pivot.plot(kind="line")` (needs matplotlib).
2. Build a heatmap-ready table: weekday rows × hour columns of payment counts.

## Self-check questions

* When would you choose `pivot_table` over `pivot`?
* Why do plotting libraries like seaborn prefer long format?
