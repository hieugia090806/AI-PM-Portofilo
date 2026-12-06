"""Day 30 capstone: a small Python + SQL data pipeline.

    CSV export (messy)  ->  clean in Python  ->  load into SQLite  ->  analyse with SQL  ->  Markdown + CSV report

Fill in every TODO (Python here, SQL in queries.sql), then run:
    python -m pytest -v        # grade
    python pipeline.py         # build output/report.md and output/revenue_by_province.csv
"""
from __future__ import annotations

import csv
import sqlite3
import sys
from datetime import datetime
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))          # so "python pipeline.py" can import sqlcheck from the top folder
from sqlcheck import load_queries  # noqa: E402

CSV_PATH = HERE / "data" / "marketplace_orders.csv"

SCHEMA = """
CREATE TABLE IF NOT EXISTS marketplace_orders (
    order_code    TEXT PRIMARY KEY,
    order_date    TEXT NOT NULL,                                  -- ISO 'YYYY-MM-DD'
    buyer_email   TEXT NOT NULL,                                  -- lower case, trimmed
    province      TEXT NOT NULL,                                  -- one of PROVINCES' values
    product_name  TEXT NOT NULL,
    quantity      INTEGER NOT NULL CHECK (quantity > 0),
    unit_price    INTEGER NOT NULL CHECK (unit_price > 0),        -- VND
    status        TEXT NOT NULL CHECK (status IN ('completed', 'cancelled', 'returned'))
);
"""

PROVINCES = {
    "tp. hcm": "Ho Chi Minh City", "tp hcm": "Ho Chi Minh City", "hcmc": "Ho Chi Minh City",
    "ho chi minh": "Ho Chi Minh City", "ho chi minh city": "Ho Chi Minh City",
    "ha noi": "Ha Noi", "hà nội": "Ha Noi", "hn": "Ha Noi",
    "da nang": "Da Nang", "đà nẵng": "Da Nang",
    "can tho": "Can Tho", "cần thơ": "Can Tho",
}

REPORT_SECTIONS = [
    ("Key numbers", "kpis"),
    ("Revenue by province", "revenue_by_province"),
    ("Top 5 products", "top_products"),
    ("Cancellations and returns by province", "problem_rate_by_province"),
    ("Daily revenue", "daily_revenue"),
]


# ---------------------------------------------------------------- 1. cleaning (pure Python)
def parse_vnd(text: str) -> int:
    """'1.290.000đ', '1,290,000 VND' or '1290000' -> 1290000. Anything else (or <= 0) -> ValueError."""
    # TODO: remove 'đ', 'VND', '.', ',' and spaces; the rest must be digits
    raise NotImplementedError("TODO: implement this")


def parse_date(text: str) -> str:
    """'30/06/2026' or '2026-06-30' -> '2026-06-30'. Invalid dates (like 31/02) -> ValueError."""
    # TODO: try both formats with datetime.strptime
    raise NotImplementedError("TODO: implement this")


def normalise_province(text: str) -> str:
    """Map spelling variants to one name using PROVINCES (case and spaces ignored). Unknown -> ValueError."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def clean_row(row: dict[str, str]) -> tuple:
    """Return the 8 cleaned values in SCHEMA column order. Raise ValueError for any invalid field.

    quantity must be a positive integer; status is lower cased and must be completed/cancelled/returned.
    """
    # TODO
    raise NotImplementedError("TODO: implement this")


# ---------------------------------------------------------------- 2. loading (Python + SQL)
def create_schema(conn: sqlite3.Connection) -> None:
    """Create the table (given)."""
    conn.executescript(SCHEMA)


def load_csv(conn: sqlite3.Connection, path: Path = CSV_PATH) -> tuple[int, int]:
    """Clean every CSV row and insert the valid ones. Return (loaded, skipped).

    Use csv.DictReader (encoding='utf-8'), clean_row, and ONE executemany with ? placeholders
    inside `with conn:` (a transaction).
    """
    # TODO
    raise NotImplementedError("TODO: implement this")


# ---------------------------------------------------------------- 3. analysis (SQL in queries.sql)
def run_named_query(conn: sqlite3.Connection, name: str) -> tuple[list[str], list[tuple]]:
    """Run the block '-- name: <name>' from queries.sql and return (column names, rows)."""
    # TODO: load_queries(HERE / "queries.sql")[name], then cursor.description for the column names
    raise NotImplementedError("TODO: implement this")


# ---------------------------------------------------------------- 4. reporting
def to_markdown_table(columns: list[str], rows: list[tuple]) -> str:
    """Return a Markdown table:
    | a | b |
    | --- | --- |
    | 1 | x |
    Numbers that are whole (like 3.0) are shown without decimals; None is shown as an empty cell.
    """
    # TODO
    raise NotImplementedError("TODO: implement this")


def export_csv(columns: list[str], rows: list[tuple], path: Path) -> None:
    """Write a CSV file with a header row (create the folder if needed)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def build_report(conn: sqlite3.Connection) -> str:
    """Return the full Markdown report: a '# Marketplace report: June 2026' title, then for every entry of
    REPORT_SECTIONS a '## <title>' heading followed by the query result as a Markdown table."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def main() -> None:
    conn = sqlite3.connect(":memory:")
    create_schema(conn)
    loaded, skipped = load_csv(conn)
    print(f"Loaded {loaded} rows, skipped {skipped} invalid rows")
    out = HERE / "output"
    out.mkdir(exist_ok=True)
    (out / "report.md").write_text(build_report(conn), encoding="utf-8")
    export_csv(*run_named_query(conn, "revenue_by_province"), out / "revenue_by_province.csv")
    print(f"Report written to {out / 'report.md'}")


if __name__ == "__main__":
    main()
