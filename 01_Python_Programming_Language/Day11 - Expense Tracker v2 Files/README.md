# Day 11: Expense Tracker v2, Files 💾

> **Phase 2: Intermediate** · Level: Intermediate · Time: about 2 hours

## What you will build

Your Day 08 expense data disappears when the program closes. Today you make it **persistent**: save and load expenses as CSV and JSON, survive broken rows in a messy file, and make backups.

```
Loaded 4 expenses from sample_data/expenses.csv (skipped bad lines: [4, 7])
Saved to data/expenses.json
Backup created: data/expenses.json.bak
```

## Concepts you will learn

| Concept | Quick example |
|---------|---------------|
| `pathlib.Path` | `Path("data") / "expenses.json"`, `.exists()`, `.parent.mkdir(parents=True, exist_ok=True)` |
| `with open(...)` | Closes the file automatically, even if an error happens |
| Always give an encoding | `open(path, "w", encoding="utf-8")` (Windows defaults to another encoding!) |
| `csv.DictWriter` / `csv.DictReader` | Rows as dicts; open CSV files with `newline=""` |
| `json.dump` / `json.load` | `json.dump(data, f, indent=2, ensure_ascii=False)` |
| Text vs bytes | `path.read_text()` vs `path.read_bytes()` |
| Line numbers while reading | `enumerate(reader, start=2)` (line 1 is the header) |

## Your tasks (in `storage.py`)

1. `save_csv(expenses, path)`: write the header `amount,category,note` and one row per expense. Create the parent folder if needed.
2. `load_csv(path)`: return `(expenses, bad_lines)`. `amount` becomes `float`. A row whose amount is not a number, or is ≤ 0, is **skipped** and its line number (header is line 1) is added to `bad_lines`. A missing file returns `([], [])`.
3. `save_json(expenses, path)` and `load_json(path)` (missing file gives `[]`). Keep Vietnamese characters readable in the file (`ensure_ascii=False`).
4. `append_csv(expense, path)`: add one row to the end of the file; write the header only if the file does not exist yet.
5. `backup(path)`: copy the file to the same name plus `.bak` (for example `expenses.json.bak`) and return the new `Path`. Missing file raises `FileNotFoundError`.
6. `write_report(expenses, path)`: write a plain text report: one line per category, sorted by total (biggest first), formatted as `f"{category:<12}{total:>12,.0f}"`, then a last line `f"{'TOTAL':<12}{grand_total:>12,.0f}"`.
7. `main()` is given: it imports the sample file, saves JSON, makes a backup and writes a report.

## How to check your work

```bash
cd "Day11 - Expense Tracker v2 Files"
python -m pytest -v
python storage.py
```

The tests use pytest's `tmp_path` fixture: a fresh temporary folder for every test, so your real files are never touched.

<details>
<summary>💡 Hints</summary>

* `path = Path(path)` at the top of each function lets callers pass either a string or a `Path`.
* In `load_csv`, wrap `float(row["amount"])` in `try / except ValueError`.
* `backup`: `new = path.with_name(path.name + ".bak")`, then `new.write_bytes(path.read_bytes())` (or use `shutil.copy2`).

</details>

## Stretch goals ⭐

1. Add a `date` column and make `load_csv` parse it; bad dates are bad lines too.
2. Add `--format csv|json` to choose the storage format (you will learn `argparse` on Day 21).
3. Import a real bank statement CSV export and map its columns to your format.

## Self-check questions

* What can go wrong if you forget `encoding="utf-8"` on Windows?
* Why do CSV files need `newline=""` when opening them?
* What is the difference between modes `"w"`, `"a"` and `"x"`?
* CSV or JSON: which one keeps types (numbers vs text)? Which one opens nicely in Excel?
