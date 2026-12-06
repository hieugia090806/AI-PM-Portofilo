# Day 02: Indexing and Slicing ✂️

> **Phase 1: NumPy** · ⏱️ 45 minutes

## What you will learn

How to pull exactly the data you need out of an array: one row, one column, a block, every value matching a condition. The data: one week of hourly temperatures from a weather station in Ho Chi Minh City, a `(7, 24)` array (day × hour).

## Concepts

| Concept | Example |
|---------|---------|
| One element | `temps[2, 14]` (day 2, 14:00) |
| Whole row / column | `temps[2]`, `temps[:, 14]` |
| Slices | `temps[:, 12:18]` (end is excluded), `temps[-2:]`, `temps[::2]` |
| Boolean mask | `temps > 31` gives a True/False array of the same shape |
| Filter with a mask | `temps[temps > 31]` (always returns 1D) |
| Count with a mask | `(temps > 31).sum(axis=1)` (True counts as 1) |
| Fancy indexing | `temps[[6, 0, 3]]` picks rows in that order |
| Combine conditions | `(a > 1) & (a < 5)`, `(a < 0) | (a > 9)`, always with brackets |

### ⚠️ Views vs copies

A **slice** is a *view*: it shares memory with the original, so changing it changes the original. Fancy indexing and boolean masks return *copies*. When a function must not change its input, call `.copy()` first (task 8).

## Your tasks (in `indexing.py`)

1. `day_temps(temps, day)` and 2. `hour_temps(temps, hour)`.
3. `afternoons(temps)`: hours 12 to 17 of every day.
4. `weekend(temps)`: the last two days with a negative slice.
5. `corners(m)`: four corner values with one fancy indexing expression.
6. `hot_readings(temps, threshold)`: all values above the threshold.
7. `hot_hours_per_day(temps, threshold)`: count per day.
8. `capped(temps, cap)`: values above `cap` set to `cap`, **without** changing the input.
9. `pick_days(temps, days)`: rows in a given order.

## How to check your work

```bash
cd "Day02 - Indexing and Slicing"
python -m pytest -v
```

<details>
<summary>💡 Hints</summary>

* `temps[:, 12:18]`: the colon before the comma means "all rows".
* Python's `and` / `or` do not work on arrays: use `&` / `|` with brackets.

</details>

## Stretch goals ⭐

1. Find the hottest hour of each day (`argmax`, tomorrow's topic).
2. Write `night(temps)` for hours 22 to 5, which wraps around midnight (`np.r_[22:24, 0:6]`).

## Self-check questions

* Why does `b = a[0:3]; b[0] = 99` change `a`, but `b = a[[0, 1, 2]]; b[0] = 99` does not?
* What shape does `temps[temps > 30]` have, and why is it not 2D?
