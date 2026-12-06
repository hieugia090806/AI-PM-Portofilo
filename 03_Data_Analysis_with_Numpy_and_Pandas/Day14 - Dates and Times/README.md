# Day 14: Dates and Times 📅

> **Phase 2: pandas Foundations** · ⏱️ 45 minutes

## What you will learn

pandas is excellent with time: extracting parts of dates, calendar maths, business days, and filling the gaps in a time series. Every forecasting or churn model needs these features.

## Concepts

| Concept | Example |
|---------|---------|
| Convert | `pd.to_datetime(s)` or `parse_dates=` when reading |
| Parts | `s.dt.year`, `.dt.month`, `.dt.day`, `.dt.hour`, `.dt.dayofweek` (Monday = 0) |
| Names | `s.dt.day_name()`, `s.dt.month_name()` |
| Format | `s.dt.strftime("%Y-%m")` |
| Durations | `pd.Timestamp("2026-06-30") - s` gives Timedeltas; `.dt.days` |
| Add time | `s + pd.Timedelta(days=7)`, `s + pd.offsets.BDay(3)` (business days) |
| Date ranges | `pd.date_range("2026-06-01", "2026-06-30", freq="D")` |
| Fill missing dates | `counts.reindex(full_range, fill_value=0)` |

### SQL ↔ pandas

| SQLite | pandas |
|--------|--------|
| `strftime('%Y-%m', order_date)` | `df.order_date.dt.strftime("%Y-%m")` |
| `julianday('2026-06-30') - julianday(d)` | `(pd.Timestamp("2026-06-30") - df.d).dt.days` |
| recursive CTE calendar (SQL Day 23) | `pd.date_range(...)` (one line!) |

## Your tasks (in `dates.py`)

1. `add_date_parts` 2. `orders_per_weekday` (calendar order) 3. `orders_per_month` 4. `payment_hours`
5. `days_since_signup` 6. `recent_orders` 7. `due_dates` (business days)
8. `calendar` 9. `daily_orders_with_zeros`

## How to check your work

```bash
cd "Day14 - Dates and Times"
python -m pytest -v
```

<details>
<summary>💡 Hints</summary>

* `value_counts()` sorts by count; `.reindex(WEEKDAYS)` puts the days in calendar order.
* `orders.groupby("order_date").size()` counts orders per day (more on `groupby` tomorrow).

</details>

## Stretch goals ⭐

1. Average number of days between a customer's consecutive orders (`groupby` + `diff`, Day 20 preview).
2. Which hour of the day has the highest average payment amount?

## Self-check questions

* What does `.dt` do, and why can you not write `s.year` directly?
* Why do time series charts need missing days filled with 0?
