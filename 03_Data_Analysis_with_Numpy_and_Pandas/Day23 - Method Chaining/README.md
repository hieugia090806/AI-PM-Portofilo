# Day 23: Method Chaining 🔗

> **Phase 3: Applied pandas** · ⏱️ 45 minutes

## What you will learn

Write a data pipeline as **one readable chain** of small, named, testable steps, instead of a long script full of `df2`, `df3`, `df_final`. This is the style of modern pandas codebases, and it mirrors how you built SQL with CTEs (SQL Day 17).

```python
report = (orders
          .pipe(only_valid)
          .pipe(add_month)
          .pipe(add_item_revenue, order_items)
          .pipe(monthly_kpis))
```

## Concepts

| Concept | Example |
|---------|---------|
| Chaining | wrap in `( ... )` and put one method per line |
| `.pipe(func, *args)` | calls `func(df, *args)`, so your own functions fit into the chain |
| `.assign(col=lambda d: ...)` | the lambda receives the frame **at that point** in the chain |
| `.loc[lambda d: condition]` | filter in the middle of a chain |
| Small functions | each step is easy to name, test and reuse |
| No mutation | every step returns a new frame (works perfectly with Copy-on-Write) |

### SQL ↔ pandas

| SQL (CTEs) | pandas (chain) |
|------------|----------------|
| `WITH valid AS (... WHERE status <> 'cancelled')` | `.pipe(only_valid)` |
| `, with_month AS (SELECT *, strftime(...) AS month FROM valid)` | `.pipe(add_month)` |
| `SELECT month, COUNT(*) ... GROUP BY month` | `.pipe(monthly_kpis)` |

## Your tasks (in `chaining.py`)

1. `only_valid` 2. `add_month` 3. `add_item_revenue` 4. `monthly_kpis`
5. `build_monthly_report`: one chain of `.pipe` calls (a test checks).
6. `top_months`

## How to check your work

```bash
cd "Day23 - Method Chaining"
python -m pytest -v
```

<details>
<summary>💡 Hints</summary>

* `.pipe(add_item_revenue, order_items)` passes `order_items` as the second argument.
* Debug a chain by commenting out the last steps, or insert `.pipe(lambda d: print(d.shape) or d)`.

</details>

## Stretch goals ⭐

1. Rewrite your Day 18 `customer_360` as a chain.
2. Write a tiny decorator (Python Day 24!) that logs the shape before and after each pipeline step.

## Self-check questions

* Why is a chain of small functions easier to test than one long script?
* What does the `lambda d:` in `assign` give you that `df["col"]` would not?
