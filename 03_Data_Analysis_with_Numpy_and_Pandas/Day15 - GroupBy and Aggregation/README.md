# Day 15: GroupBy and Aggregation 🧺

> **Phase 2: pandas Foundations** · ⏱️ 45 to 60 minutes

## What you will learn

`groupby` is pandas' `GROUP BY`, and more. It follows the **split → apply → combine** pattern: split rows into groups, compute something for each group, combine the results. You will also meet `transform` (keep every row) and `filter` (keep whole groups), which SQL has no direct equivalent for.

## Concepts

| Concept | Example |
|---------|---------|
| Count per group | `df.groupby("channel").size()` |
| One column, one function | `df.groupby("method")["amount"].sum()` |
| Named aggregations | `df.groupby("category_id").agg(n=("product_id", "count"), avg=("price", "mean"))` |
| Several keys | `df.groupby(["channel", "status"]).size()` |
| Wide table | `.unstack(fill_value=0)` moves the inner key to columns |
| Group value on every row | `df.groupby("order_id")["revenue"].transform("sum")` |
| Keep whole groups | `df.groupby("customer_id").filter(lambda g: len(g) >= 10)` |
| Row of the max per group | `df.loc[df.groupby("category_id")["price"].idxmax()]` |

### SQL ↔ pandas

| SQL | pandas |
|-----|--------|
| `SELECT method, SUM(amount) ... GROUP BY method` | `df.groupby("method")["amount"].sum()` |
| `HAVING COUNT(*) >= 10` | `.filter(lambda g: len(g) >= 10)` or filter the counts |
| `SUM(x) OVER (PARTITION BY order_id)` (SQL Day 21) | `groupby("order_id")["x"].transform("sum")` |

## Your tasks (in `grouping.py`)

1. `orders_per_channel` 2. `revenue_by_method` 3. `category_price_stats` (named aggregations)
4. `customer_order_stats` 5. `line_share_of_order` (`transform`) 6. `priciest_per_category` (`idxmax`)
7. `frequent_customers` (`filter`) 8. `channel_status_table` (`unstack`)

## How to check your work

```bash
cd "Day15 - GroupBy and Aggregation"
python -m pytest -v
```

<details>
<summary>💡 Hints</summary>

* Named aggregation syntax: `new_name=("source_column", "function")`.
* `transform` returns a Series with the **same length** as the original frame, so you can divide by it.

</details>

## Stretch goals ⭐

1. Use `as_index=False` in `groupby` and compare the result shape.
2. Custom aggregation: the most common channel per customer (`lambda s: s.mode().iloc[0]`).

## Self-check questions

* What is the difference between `agg`, `transform` and `filter`?
* Why might you prefer `size()` to `count()`? (Hint: NaN.)
