# Day 04: Aggregations and Axes 🧭

> **Phase 1: NumPy** · ⏱️ 45 minutes

## What you will learn

Summarise arrays along the right direction. The data: a `(6, 12)` array of monthly revenue for 6 VinaShop stores. "Per store" and "per month" are the same `sum`, just along a different **axis**.

## Concepts

| Concept | Example |
|---------|---------|
| Aggregate everything | `a.sum()`, `a.mean()`, `a.min()`, `a.max()`, `a.std()`, `np.median(a)` |
| `axis=0` | collapse the rows: one result **per column** (per month) |
| `axis=1` | collapse the columns: one result **per row** (per store) |
| Position of the max / min | `a.argmax(axis=1)`, `a.argmin()` |
| Cumulative | `a.cumsum(axis=1)`, `a.cumprod()` |
| Differences | `np.diff(a, axis=1)` |
| Sorting indices | `np.argsort(totals)` (ascending), `[::-1]` to reverse |
| Where is it true? | `np.flatnonzero(mask)` |

```
               axis=1 →  (across a row)
          Jan  Feb  ...  Dec
store 0 [ 720  640  ...  1120 ]   sum(axis=1) → one total per store
store 1 [ ...                 ]
   ↓ axis=0 (down a column):  sum(axis=0) → one total per month
```

ℹ️ NumPy's `std()` uses `ddof=0` (population). pandas' `.std()` uses `ddof=1` (sample). This trips up many people!

## Your tasks (in `aggregations.py`)

1. `total_per_store`, 2. `total_per_month`
3. `best_month_per_store`: index of the best month.
4. `stores_above_average`: indices of strong stores.
5. `running_total`: cumulative per store.
6. `month_over_month_pct`: growth %, shape `(stores, months - 1)`.
7. `summary`: min, max, mean, std, median of everything, rounded.
8. `top_k_stores(sales, k)`: best `k` stores, best first.
9. `share_of_company`: each store's % of total revenue.

## How to check your work

```bash
cd "Day04 - Aggregations and Axes"
python -m pytest -v
```

<details>
<summary>💡 Hints</summary>

* Convert NumPy numbers to Python floats before rounding in `summary`: `round(float(x), 2)`.
* `np.diff(sales, axis=1)` has one column fewer than `sales`, so divide by `sales[:, :-1]`.

</details>

## Stretch goals ⭐

1. Which month is best for the company overall? Which store is the most **stable** (lowest std across months)?
2. Normalise each store by its own average month to compare seasonality.

## Self-check questions

* Which axis gives "one value per column"? Say it without looking.
* Why does `top_k_stores` reverse the result of `argsort`?
