# Day 24: Data Validation ✅

> **Phase 3: Applied pandas** · ⏱️ 45 minutes

## What you will learn

"Garbage in, garbage out." Before data goes into a report or a model, professional pipelines run **automatic checks**: are the columns there, are ids unique, are values in range, do foreign keys point somewhere real? Today you build a small validation library and run it on clean and deliberately broken data.

## Concepts

| Check | pandas |
|-------|--------|
| Duplicates | `s.duplicated(keep=False)` marks **every** copy |
| Missing | `s.isna()` |
| Range | `s.between(low, high)` |
| Allowed values | `s.isin(allowed)` |
| Referential integrity (foreign key) | `child_ids.isin(parent_ids)` |
| Report | a list of dicts → `pd.DataFrame(checks)` |

These are the same rules you enforced with constraints in SQL Day 18 (`UNIQUE`, `NOT NULL`, `CHECK`, `REFERENCES`). In pandas nothing enforces them automatically, so you check them. Libraries like **pandera** and **Great Expectations** do this at scale.

## Your tasks (in `validation.py`)

1. `check_columns` 2. `check_unique` 3. `check_not_null` 4. `check_range` 5. `check_allowed`
6. `check_foreign_key` 7. `check_dates_not_future`
8. `validate_orders`: run 9 checks in the given order and return a report table.

The tests run your report on the real orders (everything must pass) and on a copy with 6 planted problems.

## How to check your work

```bash
cd "Day24 - Data Validation"
python -m pytest -v
python validation.py
```

<details>
<summary>💡 Hints</summary>

* Drop missing values before range, allowed and FK checks: `employee_id` is legitimately missing for online orders.
* `int(...)` turns NumPy integers into plain Python ints for the result dict.

</details>

## Stretch goals ⭐

1. Add `check_sum_matches(payments, order_items)`: every payment equals the order's item total plus shipping (allow a rounding tolerance).
2. Make `validate_orders` raise an error (instead of reporting) when a check marked "critical" fails.

## Self-check questions

* Why does the duplicate check use `keep=False`?
* Which checks would you run before training a churn model, and why?
