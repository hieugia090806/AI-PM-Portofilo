# Day 19: Deadline Tracker ⏰

> **Phase 2: Intermediate** · Level: Intermediate · Time: about 1.5 hours

## What you will build

A tracker for assignment deadlines: parse dates typed in different formats, count down to each deadline, label them (overdue, due today, due soon), skip weekends, and convert between time zones (Melbourne ↔ Ho Chi Minh City).

```
Today is Sun 06 Dec 2026
  ❗ overdue    COS30082 Assignment 2    Fri 04 Dec 2026  (2 days ago)
  🔥 due soon   INF10025 HD paper        Tue 08 Dec 2026  (in 2 days)
  📅 upcoming   COS40005 Final report    Fri 18 Dec 2026  (in 12 days)
```

## Concepts you will learn

| Concept | Quick example |
|---------|---------------|
| `date`, `datetime`, `timedelta` | `date(2026, 12, 6) + timedelta(days=7)` |
| Subtracting dates | `(d2 - d1).days` |
| `strptime` (string → date) | `datetime.strptime("25/12/2026", "%d/%m/%Y")` |
| `strftime` (date → string) | `d.strftime("%a %d %b %Y")` gives `Sun 06 Dec 2026` |
| `weekday()` | Monday is `0`, Sunday is `6` |
| ISO format | `date.fromisoformat("2026-12-25")`, `d.isoformat()` |
| Time zones | `timezone(timedelta(hours=7))`, `dt.astimezone(tz)` |
| Naive vs aware datetimes | An aware datetime knows its UTC offset |
| Dependency injection for "today" | Pass `today` in, so tests never depend on the real date |

## Your tasks (in `deadlines.py`)

1. `parse_date(text)`: accept `"2026-12-25"`, `"25/12/2026"` and `"25-12-2026"` (spaces around are fine). Anything else raises `ValueError`.
2. `days_until(deadline, today)`: whole days (negative when past).
3. `status(deadline, today)`: `"overdue"` (past), `"due today"`, `"due soon"` (1 to 3 days), `"upcoming"`.
4. `humanize(days)`: `"today"`, `"tomorrow"`, `"yesterday"`, `"in 5 days"`, `"5 days ago"`.
5. `format_countdown(delta)`: a `timedelta` like 2 days, 3 hours, 15 minutes becomes `"2d 03h 15m"` (ignore seconds; negative deltas raise `ValueError`).
6. `next_weekday(start, weekday)`: the next date **after** `start` that falls on `weekday` (0 = Monday).
7. `add_business_days(start, days)`: add working days, skipping Saturdays and Sundays.
8. `convert_timezone(dt, offset_hours)`: convert an **aware** datetime to the fixed UTC offset; a naive datetime raises `ValueError`.
9. `sort_by_due(tasks)`: tasks are dicts with `"title"` and `"due"` (a `date`); return a new list sorted by due date, then title.

## How to check your work

```bash
cd "Day19 - Deadline Tracker"
python -m pytest -v
python deadlines.py
```

<details>
<summary>💡 Hints</summary>

* `parse_date`: loop over a tuple of formats `("%Y-%m-%d", "%d/%m/%Y", "%d-%m-%Y")` and `try` each one; `.date()` turns a `datetime` into a `date`.
* `format_countdown`: `delta.days` gives days; `delta.seconds` gives the rest in seconds (0 to 86399).
* `next_weekday`: `ahead = (weekday - start.weekday()) % 7`, and if it is `0` use `7`.
* A datetime is aware when `dt.tzinfo is not None`.

</details>

## Stretch goals ⭐

1. Use `zoneinfo.ZoneInfo("Australia/Melbourne")` for real time zones with daylight saving. On Windows you first need `pip install tzdata`.
2. Read deadlines from a CSV file (Day 11) and print the dashboard.
3. Export the deadlines to an `.ics` calendar file that Google Calendar can import.

## Self-check questions

* Why is `datetime.now()` a problem inside a function you want to test?
* What is the difference between a naive and an aware datetime?
* What does `%m` mean in `strftime`, and how is it different from `%M`?
