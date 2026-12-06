"""Day 11: Expense Tracker v2, file storage.

Expenses use the Day 08 format: {"amount": float, "category": str, "note": str}
Fill in every TODO, then run: python -m pytest -v
"""
import csv
import json
from pathlib import Path

FIELDS = ["amount", "category", "note"]


def save_csv(expenses, path):
    """Write expenses to a CSV file with header amount,category,note."""
    path = Path(path)
    # TODO 1: create the parent folder: path.parent.mkdir(parents=True, exist_ok=True)
    # TODO 2: open with "w", encoding="utf-8", newline=""; use csv.DictWriter(f, fieldnames=FIELDS)
    raise NotImplementedError("TODO: implement this")


def load_csv(path):
    """Return (expenses, bad_lines). Missing file -> ([], [])."""
    path = Path(path)
    expenses, bad_lines = [], []
    # TODO: if not path.exists(): return expenses, bad_lines
    #   use csv.DictReader and enumerate(reader, start=2) to know the line number
    #   convert amount with float(); on ValueError or amount <= 0 record the line number
    pass
    return expenses, bad_lines


def save_json(expenses, path):
    """Write expenses as pretty JSON (indent=2, ensure_ascii=False)."""
    path = Path(path)
    # TODO
    raise NotImplementedError("TODO: implement this")


def load_json(path):
    """Return the list stored in a JSON file. Missing file -> []."""
    path = Path(path)
    # TODO
    raise NotImplementedError("TODO: implement this")


def append_csv(expense, path):
    """Append one expense to a CSV file, writing the header only for a new file."""
    path = Path(path)
    # TODO: remember whether the file existed BEFORE opening it in "a" mode
    raise NotImplementedError("TODO: implement this")


def backup(path):
    """Copy path to <name>.bak next to it and return the new Path."""
    path = Path(path)
    # TODO
    raise NotImplementedError("TODO: implement this")


def write_report(expenses, path):
    """Write a text report: categories sorted by total (desc), then a TOTAL line."""
    path = Path(path)
    # TODO: build totals per category, sort with key=lambda item: item[1], reverse=True
    raise NotImplementedError("TODO: implement this")


def main():
    here = Path(__file__).parent
    expenses, bad = load_csv(here / "sample_data" / "expenses.csv")
    print(f"Loaded {len(expenses)} expenses from sample_data/expenses.csv (skipped bad lines: {bad})")
    out = here / "data" / "expenses.json"
    save_json(expenses, out)
    print(f"Saved to data/{out.name}")
    print(f"Backup created: data/{backup(out).name}")
    write_report(expenses, here / "data" / "report.txt")
    print((here / "data" / "report.txt").read_text(encoding="utf-8"))


if __name__ == "__main__":
    main()
