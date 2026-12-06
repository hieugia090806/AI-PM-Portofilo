"""Helpers shared by every Day: build the practice database, read your queries, grade them.

You do not need to edit this file.
"""
from __future__ import annotations

import json
import math
import re
import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SEED = ROOT / "data" / "shop.sql"
_TEMPLATE: sqlite3.Connection | None = None
NAME_RE = re.compile(r"^--\s*name:\s*(\w+)\s*$", re.MULTILINE)


# ---------------------------------------------------------------- database
def _template() -> sqlite3.Connection:
    global _TEMPLATE
    if _TEMPLATE is None:
        _TEMPLATE = sqlite3.connect(":memory:")
        _TEMPLATE.executescript(SEED.read_text(encoding="utf-8"))
    return _TEMPLATE


def fresh_db(day_dir: str | Path | None = None) -> sqlite3.Connection:
    """Return a brand new in-memory copy of the VinaShop database.

    If the day folder contains setup.sql, it is run on top of the shop data.
    """
    conn = sqlite3.connect(":memory:")
    _template().backup(conn)
    conn.execute("PRAGMA foreign_keys = ON")
    if day_dir is not None:
        setup = Path(day_dir) / "setup.sql"
        if setup.exists():
            conn.executescript(setup.read_text(encoding="utf-8"))
    return conn


# ---------------------------------------------------------------- queries.sql
def load_queries(path: str | Path) -> dict[str, str]:
    """Parse a queries.sql file into {name: sql}. Blocks start with '-- name: <name>'."""
    text = Path(path).read_text(encoding="utf-8")
    matches = list(NAME_RE.finditer(text))
    blocks = {}
    for i, m in enumerate(matches):
        end = matches[i + 1].start() if i + 1 < len(matches) else len(text)
        blocks[m.group(1)] = text[m.end():end].strip()
    return blocks


def strip_comments(sql: str) -> str:
    sql = re.sub(r"/\*.*?\*/", "", sql, flags=re.DOTALL)
    return "\n".join(line.split("--")[0] if "'" not in line else line
                     for line in sql.splitlines()).strip()


def get_sql(day_dir: str | Path, name: str) -> str:
    queries = load_queries(Path(day_dir) / "queries.sql")
    if name not in queries:
        raise KeyError(f"No block '-- name: {name}' in queries.sql (did you delete or rename it?)")
    sql = queries[name]
    if not strip_comments(sql):
        raise AssertionError(f"'{name}' is still empty: write your SQL under its comment block in queries.sql")
    return sql


def split_statements(sql: str) -> list[str]:
    """Split a script into complete statements (understands trigger bodies with BEGIN ... END;)."""
    statements, buffer = [], ""
    for line in sql.splitlines(keepends=True):
        buffer += line
        if sqlite3.complete_statement(buffer):
            if strip_comments(buffer):
                statements.append(buffer.strip())
            buffer = ""
    if strip_comments(buffer):
        statements.append(buffer.strip())
    return statements


def run_query(conn: sqlite3.Connection, sql: str) -> tuple[list[str], list[tuple]]:
    """Run ONE SELECT statement and return (column names, rows)."""
    cur = conn.execute(sql.strip().rstrip(";"))
    columns = [d[0] for d in cur.description] if cur.description else []
    return columns, cur.fetchall()


def run_script(conn: sqlite3.Connection, day_dir: str | Path, name: str) -> None:
    """Run a block that may contain several statements (CREATE, INSERT, UPDATE, ...)."""
    conn.executescript(get_sql(day_dir, name))


# ---------------------------------------------------------------- grading
def _same(a, b) -> bool:
    if isinstance(a, (int, float)) and isinstance(b, (int, float)) and not isinstance(a, bool):
        return math.isclose(a, b, rel_tol=1e-9, abs_tol=0.006)
    return a == b


def _rows_equal(r1, r2) -> bool:
    return len(r1) == len(r2) and all(_same(a, b) for a, b in zip(r1, r2))


def _key(row):
    return tuple((0, "") if v is None else (1, str(v)) if isinstance(v, str) else (2, f"{v:020.6f}") for v in row)


def expected_for(test_file: str | Path) -> dict:
    path = Path(test_file).parent / "expected.json"
    return json.loads(path.read_text(encoding="utf-8"))


def assert_query(test_file: str | Path, name: str) -> None:
    """Compare the result of query `name` with expected.json (used by the tests)."""
    day_dir = Path(test_file).parent
    exp = expected_for(test_file)[name]
    sql = get_sql(day_dir, name)
    conn = fresh_db(day_dir)
    try:
        columns, rows = run_query(conn, sql)
    except sqlite3.Error as err:
        raise AssertionError(f"SQL error in '{name}': {err}") from None
    want_cols = [c.lower() for c in exp["columns"]]
    got_cols = [c.lower() for c in columns]
    assert got_cols == want_cols, f"'{name}' columns differ.\n  expected: {exp['columns']}\n  got:      {columns}"
    want = [tuple(r) for r in exp["rows"]]
    got = [tuple(r) for r in rows]
    hint = f"\n  Tip: see your output with:  python run.py {day_dir.name[3:5]} {name}"
    assert len(got) == len(want), f"'{name}' returned {len(got)} rows, expected {len(want)}.{hint}"
    if not exp["ordered"]:
        got, want = sorted(got, key=_key), sorted(want, key=_key)
    for i, (g, w) in enumerate(zip(got, want)):
        assert _rows_equal(g, w), (
            f"'{name}' row {i + 1} differs"
            f"{' (order matters here: check ORDER BY)' if exp['ordered'] else ''}.\n"
            f"  expected: {w}\n  got:      {g}{hint}")
