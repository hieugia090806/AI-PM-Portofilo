# Day 04: Grade Calculator 🎓

> **Phase 1: Foundations** · Level: Basic · Time: about 1.5 hours
> *(Migrated from the old `01_Basics_Grade_Calculator` project.)*

## What you will build

A program that collects your unit scores, converts them to the Swinburne grade scale and prints a report. Today is all about **loops**: you will total, count and find the max/min **by hand** before Python's shortcuts make it easy.

```
Subject name (q to quit): COS30082
Score: 85
Subject name (q to quit): INF10025
Score: abc
  ⚠ Please enter a number.
Score: 72
Subject name (q to quit): q

===== REPORT =====
COS30082      85.0  HD
INF10025      72.0  D
------------------
Average : 78.5 (D)
Passed  : 2/2
Highest : 85.0 | Lowest: 72.0
```

## Swinburne grade scale

| Score | Grade |
|-------|-------|
| 80 to 100 | HD |
| 70 to 79.99 | D |
| 60 to 69.99 | C |
| 50 to 59.99 | P |
| 0 to 49.99 | N |

## Concepts you will learn

| Concept | Quick example |
|---------|---------------|
| `for` loop over a list | `for s in scores:` |
| Accumulator pattern | `total = 0` then `total += s` inside the loop |
| Counter pattern | `count = 0` then `if s >= 50: count += 1` |
| `while True` + `break` | Keep asking until the user types `q` |
| `continue` | Skip to the next loop iteration |
| Two lists in parallel | `subjects[i]` matches `scores[i]` |
| Mini `try / except` (preview) | `try: x = float(raw)` / `except ValueError: ...` (Day 12 goes deep) |

## Your tasks (in `grade_calculator.py`)

1. `is_valid_score(score)`: `True` if the score is between 0 and 100.
2. `to_letter_grade(score)`: return `"HD"`, `"D"`, `"C"`, `"P"` or `"N"`; invalid score raises `ValueError`.
3. `calculate_average(scores)`: use a **`for` loop** (no `sum()` yet). Empty list gives `0.0`. Round to 2 decimals.
4. `count_passed(scores)`: how many scores are 50 or more.
5. `highest_and_lowest(scores)`: return `(highest, lowest)` using a loop (no `max()`/`min()`). Empty list gives `(None, None)`.
6. `read_score()`: ask again and again until the user enters a valid number from 0 to 100.
7. `main()`: loop asking for subject name and score until `q`, then print the report.

## How to check your work

```bash
cd "Day04 - Grade Calculator"
python -m pytest -v
python grade_calculator.py
```

<details>
<summary>💡 Hints</summary>

* For `highest_and_lowest`, start with `highest = lowest = scores[0]`, then loop over the rest.
* Align columns with `f"{name:<12} {score:>5.1f}  {grade}"`.
* `"Q".lower() == "q"` makes the quit command case insensitive.

</details>

## Stretch goals ⭐

1. Compute a **weighted** average (WAM) using credit points per unit.
2. Draw a text bar chart: `COS30082 ████████▌ 85`.
3. Stop the program politely when the user presses `Ctrl+C` (catch `KeyboardInterrupt`).

## Self-check questions

* What is the difference between `break` and `continue`?
* What would happen in `while True:` if you forgot the `break`?
* After today you may use `sum()`, `max()` and `min()`. Rewrite tasks 3 and 5 in one line each.
