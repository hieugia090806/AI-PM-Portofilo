# Day 20: Window Operations 🪟

> **Phase 3: Applied pandas** · ⏱️ 45 minutes

## What you will learn

Everything from SQL's window functions (Days 21 and 22), the pandas way: numbering each customer's orders, time since the previous order, ranking within a group, top N per group, running totals and quartiles.

## Concepts

| SQL (window function) | pandas |
|-----------------------|--------|
| `ROW_NUMBER() OVER (PARTITION BY c ORDER BY d)` | sort by `c, d`, then `groupby(c).cumcount() + 1` |
| `LAG(d) OVER (PARTITION BY c ORDER BY d)` | sort, then `groupby(c)[d].shift()` |
| `d - LAG(d)` | `groupby(c)[d].diff()` |
| `DENSE_RANK() OVER (PARTITION BY g ORDER BY x DESC)` | `groupby(g)[x].rank(method="dense", ascending=False)` |
| Top N per group | sort, then `groupby(g).head(n)` |
| `SUM(x) OVER (ORDER BY t)` | sort, then `x.cumsum()` (per group: `groupby(g)[x].cumsum()`) |
| `SUM(x) OVER (PARTITION BY g)` | `groupby(g)[x].transform("sum")` |
| `NTILE(4) OVER (ORDER BY x DESC)` | `pd.qcut(x.rank(method="first", ascending=False), 4, labels=[1, 2, 3, 4])` |

⚠️ In pandas, **sort first**: `cumcount`, `shift` and `diff` follow the current row order.

## Your tasks (in `window_ops.py`)

1. `order_sequence` 2. `days_since_previous` 3. `price_rank_in_category` 4. `top_n_per_category`
5. `running_spend` 6. `first_orders` 7. `spend_quartile`

## How to check your work

```bash
cd "Day20 - Window Operations"
python -m pytest -v
```

<details>
<summary>💡 Hints</summary>

* `rank` returns floats: `.astype(int)` at the end.
* `pd.qcut` needs distinct values to cut on; ranking with `method="first"` guarantees that.

</details>

## Stretch goals ⭐

1. Rolling 3-order average spend per customer: `groupby("customer_id")["amount"].transform(lambda s: s.rolling(3, min_periods=1).mean())`.
2. Each customer's second order and the days between their first and second order.

## Self-check questions

* Why does `groupby().shift()` need the data sorted first?
* What is the difference between `rank(method="dense")`, `"min"` and `"first"`?
