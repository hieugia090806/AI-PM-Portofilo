# Day 11: Selecting and Filtering 🎯

> **Phase 2: pandas Foundations** · ⏱️ 45 minutes

## What you will learn

pandas has several ways to pick rows and columns. Today you learn the ones professionals use and the one classic trap (chained assignment).

## Concepts

| Concept | Example |
|---------|---------|
| Boolean mask | `df[df["price"] > 1_000_000]` |
| Several conditions | `df[(df.price > 1e6) & (df.stock > 0)]`: `&`, `|`, `~`, always with brackets |
| Rows and columns by **label** | `df.loc[mask, ["name", "price"]]` |
| Rows and columns by **position** | `df.iloc[:5, :3]` |
| In a list | `df["status"].isin(["pending", "shipped"])` |
| Range (inclusive) | `df["order_date"].between("2026-06-01", "2026-06-30")` |
| SQL-like text | `df.query("channel == 'store' and status == 'delivered'")` |
| Top N | `df.nlargest(5, "price")`, `df.nsmallest(...)` |
| Change values safely | `out = df.copy(); out.loc[mask, "price"] = 199_000` |

### SQL ↔ pandas

| SQL | pandas |
|-----|--------|
| `WHERE price >= 10000000` | `df[df["price"] >= 10_000_000]` |
| `WHERE status NOT IN ('a', 'b')` | `df[~df["status"].isin(["a", "b"])]` |
| `ORDER BY stock DESC LIMIT 4` | `df.nlargest(4, "stock")` |

### ⚠️ Chained assignment

```python
df[df.product_id == 10]["price"] = 199_000      # WRONG: changes a temporary copy, df is unchanged
df.loc[df.product_id == 10, "price"] = 199_000  # RIGHT
```

From pandas 3.0 ("Copy-on-Write"), the wrong version **never** works, so learn `.loc` now.

## Your tasks (in `filtering.py`)

1. `expensive_products` 2. `first_rows_cols` 3. `active_in_categories` 4. `orders_between`
5. `delivered_store_orders` (with `query`) 6. `open_orders` 7. `top_n` 8. `missing_contact`
9. `with_new_price`: change one value on a copy.

## How to check your work

```bash
cd "Day11 - Selecting and Filtering"
python -m pytest -v
```

<details>
<summary>💡 Hints</summary>

* `.between` works on datetime columns with date strings.
* Python's `and`/`or` fail on Series ("truth value of a Series is ambiguous"): use `&`/`|`.

</details>

## Stretch goals ⭐

1. Customers whose email domain is `swin.edu.au` (`.str.endswith`, tomorrow's topic).
2. Use `df.query("price > @limit")` with a Python variable.

## Self-check questions

* When do you use `loc` and when `iloc`?
* Why does chained assignment fail silently in older pandas?
