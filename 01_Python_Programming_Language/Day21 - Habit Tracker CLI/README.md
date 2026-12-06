# Day 21: Habit Tracker CLI ✅

> **Phase 2: Intermediate** · Level: Intermediate+ · Time: about 2 hours

## What you will build

A real command line tool, with sub-commands and `--help`, like `git` or `pip`. It tracks daily habits in a JSON file and computes streaks.

```
$ python habits.py add "Read 20 pages"
Added habit 'read 20 pages'.
$ python habits.py check "read 20 pages"
Checked in 'read 20 pages' for 2026-12-06.
$ python habits.py check "read 20 pages" --date 2026-12-05
Checked in 'read 20 pages' for 2026-12-05.
$ python habits.py list
read 20 pages        streak 2  (best 2, total 2)
$ python habits.py --help
usage: habits [-h] [--file FILE] {add,check,list,streak} ...
```

## Concepts you will learn

| Concept | Quick example |
|---------|---------------|
| `argparse.ArgumentParser` | `parser = argparse.ArgumentParser(prog="habits")` |
| Positional vs optional args | `add_argument("name")` vs `add_argument("--date")` |
| Sub-commands | `sub = parser.add_subparsers(dest="command", required=True)` |
| `type=` conversion | `add_argument("--date", type=date.fromisoformat)` |
| `main(argv=None)` | Passing a list makes the CLI easy to test: `main(["list"])` |
| Exit codes | `0` success, non zero failure; `sys.exit(main())` |
| Printing errors to stderr | `print("Error: ...", file=sys.stderr)` |
| JSON as a tiny database | Load at start, save at the end |

## Your tasks (in `habits.py`)

Data format in the JSON file: `{"read 20 pages": ["2026-12-05", "2026-12-06"], ...}`

1. `load_data(path)` / `save_data(data, path)`: missing file means `{}`; save with `indent=2`.
2. `normalise(name)`: strip, lower case, collapse inner spaces (`"  Read   20 Pages "` gives `"read 20 pages"`).
3. `add_habit(data, name)`: duplicate raises `ValueError`.
4. `check_in(data, name, day)`: unknown habit raises `KeyError`; returns `False` if that day was already checked, else stores the ISO date (list kept sorted) and returns `True`.
5. `current_streak(dates, today)`: number of consecutive days ending **today**, or ending **yesterday** if today is not checked yet. Otherwise `0`.
6. `longest_streak(dates)`.
7. `build_parser()`: global option `--file` (default `habits.json`) and sub-commands `add NAME`, `check NAME [--date YYYY-MM-DD]`, `list`, `streak NAME`.
8. `main(argv=None, today=None)`: run the command, save when data changed, print messages like the example. On `ValueError` or `KeyError` print `Error: ...` to **stderr** and return `1`; otherwise return `0`.

## How to check your work

```bash
cd "Day21 - Habit Tracker CLI"
python -m pytest -v
python habits.py --help
python habits.py add "Drink water"
```

<details>
<summary>💡 Hints</summary>

* Streaks: turn the strings into a `set` of `date` objects, then walk backwards one day at a time with `timedelta(days=1)` while the day is in the set.
* `longest_streak`: sort the dates; a run continues when `d - previous == timedelta(days=1)`.
* `argparse` calls `sys.exit(2)` on bad input; tests catch that with `pytest.raises(SystemExit)`.
* `KeyError` messages come with quotes; `err.args[0]` gives the plain text.

</details>

## Stretch goals ⭐

1. `delete NAME` and `rename OLD NEW` sub-commands.
2. `history NAME` prints the last 4 weeks as a GitHub style grid: `■ □ ■ ■`.
3. Add colours with ANSI codes, or install the `rich` library and print a table.

## Self-check questions

* Why does `main` accept `argv=None` instead of reading `sys.argv` directly?
* What is the difference between `nargs="?"`, `nargs="*"` and `nargs="+"`?
* Why should errors go to `stderr` instead of `stdout`?
