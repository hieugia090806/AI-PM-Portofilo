# Day 28: Performance ⚡

> **Phase 3: Applied pandas** · ⏱️ 45 minutes

## What you will learn

Your code works on 600 rows; will it work on 60 million? Today you measure the speed difference between loops, `apply` and vectorised code (often **100×**), use `eval`, and process a file in **chunks** when it does not fit in memory.

## Concepts

| Approach | Speed | Use it when |
|----------|-------|-------------|
| `for _, row in df.iterrows()` | 🐢 very slow | almost never |
| `df.apply(f, axis=1)` | 🐢 slow (a Python loop in disguise) | complex logic that cannot be vectorised |
| Column arithmetic `df.a * df.b` | 🚀 fast | almost always |
| NumPy on `df.a.to_numpy()` | 🚀 fastest | hot loops, numeric work |
| `df.eval("c = a * b")` | 🚀 fast, readable | long formulas on big frames |
| `pd.read_csv(path, chunksize=n)` | memory safe | files bigger than RAM |
| `usecols=` and `dtype=` when reading | less memory, faster | always on big files |

Measure, do not guess: `time.perf_counter()` (or `%timeit` in Jupyter). Take the **best** of several runs: the first run is often slower (caches).

## Your tasks (in `performance.py`)

1. `revenue_apply` 2. `revenue_vectorised` 3. `revenue_numpy` 4. `add_revenue_eval`
5. `best_time` 6. `revenue_by_status_chunked`

`revenue_loop` is given as the slow reference. The tests check all versions agree and that yours is at least 10× faster than the loop. A 200,000 row CSV is generated for the chunking test.

## How to check your work

```bash
cd "Day28 - Performance"
python -m pytest -v
python performance.py        # prints the timings of all four versions
```

<details>
<summary>💡 Hints</summary>

* Chunks: compute a per-status Series for each chunk and combine with `total.add(part, fill_value=0)`.
* `best_time` should return the `min` of the measured durations.

</details>

## Stretch goals ⭐

1. Save the 200,000 rows as **Parquet** (`df.to_parquet`, needs `pyarrow`) and compare file size and read time with CSV.
2. Try `pd.read_csv(..., engine="pyarrow")`.

## Self-check questions

* Why is `apply(axis=1)` slow even though it looks like one call?
* When would you reach for chunking instead of buying a bigger machine?
