"""Run SQL against the VinaShop practice database and print the result as a table.

Examples (run from this folder):
    python run.py 3 q2              run query q2 of Day 03 (your queries.sql)
    python run.py 3                 run every query of Day 03
    python run.py sql "SELECT * FROM cities"
    python run.py tables            list all tables and their columns
"""
import sqlite3
import sys
from pathlib import Path

from sqlcheck import ROOT, fresh_db, load_queries, run_query, split_statements, strip_comments

MAX_ROWS = 25


def show(columns, rows):
    if not columns:
        print("(statement executed, nothing to show)")
        return
    shown = rows[:MAX_ROWS]
    cells = [[("NULL" if v is None else str(v)) for v in r] for r in shown]
    widths = [min(40, max([len(c)] + [len(r[i]) for r in cells])) for i, c in enumerate(columns)]
    line = "-+-".join("-" * w for w in widths)
    print(" | ".join(c.ljust(w)[:w] for c, w in zip(columns, widths)))
    print(line)
    for r in cells:
        print(" | ".join(v.ljust(w)[:w] for v, w in zip(r, widths)))
    extra = f" (showing first {MAX_ROWS})" if len(rows) > MAX_ROWS else ""
    print(f"\n{len(rows)} row(s){extra}")


def day_folder(number):
    matches = sorted(ROOT.glob(f"Day{int(number):02d}*"))
    if not matches:
        sys.exit(f"No folder for day {number}")
    return matches[0]


def run_block(conn, title, sql):
    print(f"\n=== {title} ===")
    if not strip_comments(sql):
        print("(empty: not written yet)")
        return
    try:
        statements = split_statements(sql)
        for s in statements[:-1]:
            conn.execute(s)
        show(*run_query(conn, statements[-1]))
    except sqlite3.Error as err:
        print(f"SQL error: {err}")


def main(argv):
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return
    if argv[0] == "tables":
        conn = fresh_db()
        for (name,) in conn.execute("SELECT name FROM sqlite_master WHERE type='table' ORDER BY name"):
            cols = [f"{c[1]} {c[2]}" for c in conn.execute(f"PRAGMA table_info({name})")]
            count = conn.execute(f"SELECT COUNT(*) FROM {name}").fetchone()[0]
            print(f"{name} ({count} rows)\n    " + ", ".join(cols))
        return
    if argv[0] == "sql":
        run_block(fresh_db(), "ad hoc query", " ".join(argv[1:]))
        return
    folder = day_folder(argv[0])
    queries = load_queries(folder / "queries.sql")
    names = argv[1:] or list(queries)
    conn = fresh_db(folder)
    conn.isolation_level = None          # let BEGIN / COMMIT / ROLLBACK in your scripts work as written
    for name in names:
        if name not in queries:
            sys.exit(f"No query named {name!r} in {folder.name}/queries.sql")
        run_block(conn, f"{folder.name} :: {name}", queries[name])


if __name__ == "__main__":
    main(sys.argv[1:])
