# Day 13: Transforming Columns 🛠️

> **Phase 2: pandas Foundations** · ⏱️ 45 minutes

## What you will learn

Create new columns from existing ones: calculations, categories from numbers (binning), lookups from another table (mapping), conditional labels. In ML this is called **feature engineering**, and it often matters more than the choice of model.

## Concepts

| Concept | Example |
|---------|---------|
| Several new columns | `df.assign(profit=..., margin=lambda d: d.profit / d.price)` |
| Bins with your edges | `pd.cut(df.price, bins=[0, 1e6, 1e7, np.inf], labels=[...], right=False)` |
| Equal-sized bins | `pd.qcut(df.price, 4, labels=["Q1", "Q2", "Q3", "Q4"])` |
| Lookup | `df.city_id.map(cities.set_index("city_id")["region"])` |
| If / else | `np.where(cond, a, b)` |
| Many conditions | `np.select([c1, c2], [v1, v2], default=v3)` |
| Rename | `df.rename(columns={"old": "new"})`, `df.columns.str.lower()` |
| Avoid `.apply` for maths | vectorised code is 10 to 100 times faster |

### SQL ↔ pandas

| SQL | pandas |
|-----|--------|
| `CASE WHEN price < 1000000 THEN 'budget' ... END` | `pd.cut(...)` or `np.select(...)` |
| `SELECT ..., price - cost AS profit` | `df.assign(profit=df.price - df.cost)` |
| `JOIN cities USING (city_id)` (for one column) | `df.city_id.map(lookup_series)` |

## Your tasks (in `transform.py`)

1. `add_margin` 2. `price_band` (`pd.cut`) 3. `price_quartile` (`pd.qcut`) 4. `region_of_customers` (`map`)
5. `line_revenue` 6. `vat_price` (`np.where`, a test forbids `.apply`) 7. `age_group` (`np.select`)
8. `tidy_columns`: clean messy column names.

## How to check your work

```bash
cd "Day13 - Transforming Columns"
python -m pytest -v
```

<details>
<summary>💡 Hints</summary>

* Inside `assign`, a `lambda d: ...` receives the frame **including** the columns created earlier in the same call.
* `np.select` returns a NumPy array: wrap it in `pd.Series(..., index=df.index, name=...)`.

</details>

## Stretch goals ⭐

1. Time `vat_price` with `np.where` against a version using `.apply(lambda row: ..., axis=1)` (`%timeit` in Jupyter, or `time.perf_counter`).
2. Use `pd.cut` to bucket customers by `signup_date` year.

## Self-check questions

* What is the difference between `pd.cut` and `pd.qcut`?
* Why is `.map` with a Series a safer lookup than a Python dict when ids might be missing?
