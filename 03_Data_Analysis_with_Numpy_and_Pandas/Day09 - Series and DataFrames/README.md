# Day 09: Series and DataFrames 🐼

> **Phase 2: pandas Foundations** · ⏱️ 45 minutes

## What you will learn

pandas adds **labels** and **mixed column types** on top of NumPy. A `Series` is a labelled 1D array; a `DataFrame` is a table of Series sharing one index, like a spreadsheet or a SQL table you can program.

## Concepts

| Concept | Example |
|---------|---------|
| Import convention | `import pandas as pd` |
| Series | `pd.Series({"mouse": 290000, "cooker": 1290000}, name="price")` |
| DataFrame | `pd.DataFrame({"product": [...], "price": [...]})` |
| Look at it | `df.head()`, `df.shape`, `df.columns`, `df.dtypes`, `df.info()` |
| One column (a Series) | `df["price"]` |
| Several columns | `df[["product", "price"]]` |
| New column without changing df | `df.assign(stock_value=df["price"] * df["stock"])` |
| Index | `df.set_index("product")`, `df.reset_index()` |
| Label lookup | `df.loc["Clean Code", "price"]` |
| Sort | `df.sort_values("price", ascending=False)` |
| Index alignment | `a + b` matches labels, not positions! `a.add(b, fill_value=0)` |

### SQL ↔ pandas

| SQL | pandas |
|-----|--------|
| `SELECT product, price FROM t` | `df[["product", "price"]]` |
| `ORDER BY price DESC` | `df.sort_values("price", ascending=False)` |
| `SELECT *, price * stock AS value` | `df.assign(value=df.price * df.stock)` |

## Your tasks (in `pandas_basics.py`)

1. `price_series(prices)` 2. `products_frame(names, prices, stocks)` 3. `frame_info(df)`
4. `with_stock_value(df)`: a new column, input unchanged.
5. `indexed_by_product(df)` 6. `price_of(indexed, product)`
7. `series_summary(s)`: mean, max and the label of the max.
8. `most_valuable_first(df)`: sort by a computed value without leaving it in the result.
9. `combine_stock(a, b)`: add two Series with different labels.

## How to check your work

```bash
cd "Day09 - Series and DataFrames"
python -m pytest -v
```

<details>
<summary>💡 Hints</summary>

* `pd.Series([1, 2], index=["a", "b"]) + pd.Series([10], index=["b"])` gives `NaN` for `a`. That is why `fill_value=0` matters.
* `df.dtypes.items()` loops over `(column, dtype)` pairs.

</details>

## Stretch goals ⭐

1. Create the same DataFrame from a list of dicts: `pd.DataFrame([{"product": ..., "price": ...}, ...])`.
2. Try `df.T` (transpose) and `df.describe()`.

## Self-check questions

* What is the difference between `df["price"]` and `df[["price"]]`?
* Why does adding two Series sometimes produce `NaN`?
