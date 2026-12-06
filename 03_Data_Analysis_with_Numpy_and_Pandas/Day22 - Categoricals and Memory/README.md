# Day 22: Categoricals and Memory 🧠

> **Phase 3: Applied pandas** · ⏱️ 45 minutes

## What you will learn

Text columns with few distinct values (status, channel, city) waste memory: every row stores its own copy of the string. The **category** dtype stores each value once plus small integer codes. You will also downcast numbers and give categories a meaningful **order**. On big datasets this is the difference between "fits in RAM" and "crashes".

## Concepts

| Concept | Example |
|---------|---------|
| Measure memory | `df.memory_usage(deep=True).sum()` (`deep=True` counts the text itself) |
| Category dtype | `df["status"].astype("category")` |
| Ordered categories | `pd.CategoricalDtype(["pending", "shipped", ...], ordered=True)` |
| Compare by business order | `s < "delivered"` works on an ordered categorical |
| Keep empty categories in counts | `s.value_counts(sort=False)` on a categorical |
| Codes | `s.cat.codes` (the integers stored underneath) |
| Smaller numbers | `pd.to_numeric(s, downcast="integer")` (`int64` → `int8` when values are small) |
| Pick columns by type | `df.select_dtypes("integer")`, `"float"`, `"object"` |

When **not** to use category: a column that is almost unique (emails, JSON text): the lookup table becomes as big as the data.

## Your tasks (in `categoricals.py`)

1. `memory_mb` 2. `to_category` 3. `ordered_status` 4. `not_yet_delivered` 5. `status_counts_all`
6. `downcast` 7. `optimise` (returns the optimised frame and the % saved)

## How to check your work

```bash
cd "Day22 - Categoricals and Memory"
python -m pytest -v
python categoricals.py
```

<details>
<summary>💡 Hints</summary>

* `df.astype({"a": "category", "b": "category"})` converts several columns at once.
* "Share of unique values" = `s.nunique() / len(s)`.

</details>

## Stretch goals ⭐

1. Read `events.csv` with `dtype={"event_type": "category"}` directly in `read_csv`.
2. Generate a 1,000,000 row version of `orders` (`pd.concat([orders] * 3334)`) and measure the saving there.

## Self-check questions

* Why does a categorical make `groupby` faster as well as smaller?
* What goes wrong if you sort an **unordered** status column?
