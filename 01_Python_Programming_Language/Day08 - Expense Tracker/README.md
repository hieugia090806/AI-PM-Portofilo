# Day 08: Expense Tracker 💸

> **Phase 1: Foundations** · Level: Basic+ · Time: about 2 hours
> *(Migrated from the old `02_Data_Structures_Expense_Tracker` project. Day 11 upgrades it to save data in files.)*

## What you will build

A terminal app that tracks your spending in memory. Each expense is a `dict`, and all expenses live in a `list`:

```python
{"amount": 45000.0, "category": "food", "note": "Banh mi"}
```

```
1) Add  2) List  3) Summary  4) Top 3  5) Search  0) Exit
> 3
Total: 245,000
  food          125,000  (51.0%)
  transport     120,000  (49.0%)
```

## Concepts you will learn

| Concept | Quick example |
|---------|---------------|
| `list` (ordered, mutable) | `xs.append(5)`, `xs[0]`, `xs[-1]`, `xs[1:3]`, `len(xs)` |
| `tuple` (immutable) | `point = (3, 4)`; `x, y = point` (unpacking) |
| `dict` (key → value) | `d["food"]`, `d.get("food", 0)`, `for k, v in d.items():` |
| `set` (no duplicates) | `{e["category"] for e in expenses}` |
| List comprehension | `[e for e in expenses if e["amount"] > 100]` |
| Dict comprehension | `{k: round(v, 1) for k, v in d.items()}` |
| `sorted` with `key` | `sorted(xs, key=lambda e: e["amount"], reverse=True)` |
| Handy built-ins | `sum()`, `max()`, `min()`, `any()`, `all()`, `enumerate()` |
| Mutability and references | Passing a list to a function and calling `append` changes the original list |

## Your tasks (in `expense_tracker.py`)

1. `create_expense(amount, category, note="")`: return the dict. `amount` must be > 0, else `ValueError`. `category` is `strip()`ped and lower cased; an empty category raises `ValueError`. Store `amount` as `float`.
2. `add_expense(expenses, expense)`: append to the list **in place** (return nothing).
3. `total_spent(expenses)`: total of all amounts using `sum()` and a generator expression, rounded to 2 decimals.
4. `total_by_category(expenses)`: return `{category: total}`.
5. `filter_by_category(expenses, category)`: a **list comprehension**, case insensitive.
6. `unique_categories(expenses)`: a **set comprehension**.
7. `top_n_expenses(expenses, n=3)`: the `n` biggest expenses, biggest first, using `sorted` with a `lambda`.
8. `category_percentages(expenses)`: `{category: percent}` rounded to 1 decimal using a **dict comprehension**. Empty list gives `{}`.
9. `search_notes(expenses, keyword)`: expenses whose `note` contains the keyword (case insensitive).
10. `main()`: finish the menu (Add, Summary, Search).

## How to check your work

```bash
cd "Day08 - Expense Tracker"
python -m pytest -v
python expense_tracker.py
```

<details>
<summary>💡 Hints</summary>

* `totals[cat] = totals.get(cat, 0) + e["amount"]` is the classic "count into a dict" pattern.
* `category_percentages` can reuse `total_by_category` and `total_spent`.
* In `main`, one `try / except ValueError` can catch both a bad `float()` and an error from `create_expense`.

</details>

## Stretch goals ⭐

1. Add a `date` field (`"2026-12-06"`) and `total_by_month(expenses)` returning `{"2026-12": ...}`.
2. Rewrite `total_by_category` with `collections.defaultdict(float)` and compare.
3. `budget_alerts(expenses, budgets)` returns the categories that went over budget.

## Self-check questions

* Why does `add_expense` not need to `return` for the outside list to change?
* Why should you **never** write `def f(items=[]):`? (Search "mutable default argument".)
* When would you pick a `tuple` over a `list`? A `set` over a `list`?
* What is the difference between `d["x"]` and `d.get("x")` when the key is missing?
