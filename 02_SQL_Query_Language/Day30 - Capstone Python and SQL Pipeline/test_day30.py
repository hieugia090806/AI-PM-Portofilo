"""Tests for Day 30. Run: python -m pytest -v"""
import csv
import json
import math
import sqlite3
from pathlib import Path

import pytest

import pipeline as pl

DAY = Path(__file__).parent
EXPECTED = json.loads((DAY / "expected.json").read_text(encoding="utf-8"))


# ---------------------------------------------------------------- cleaning
@pytest.mark.parametrize("text, value", [("1.290.000đ", 1290000), ("1,290,000 VND", 1290000), ("290000", 290000),
                                         (" 450.000 đ ", 450000)])
def test_parse_vnd(text, value):
    assert pl.parse_vnd(text) == value


@pytest.mark.parametrize("bad", ["free", "", "0", "-5", "12abc"])
def test_parse_vnd_invalid(bad):
    with pytest.raises(ValueError):
        pl.parse_vnd(bad)


def test_parse_date():
    assert pl.parse_date("30/06/2026") == "2026-06-30"
    assert pl.parse_date(" 2026-06-01 ") == "2026-06-01"
    for bad in ["31/02/2026", "June 1", "2026/06/01"]:
        with pytest.raises(ValueError):
            pl.parse_date(bad)


def test_normalise_province():
    assert pl.normalise_province(" TP. HCM ") == "Ho Chi Minh City"
    assert pl.normalise_province("Hà Nội") == "Ha Noi"
    assert pl.normalise_province("đà nẵng") == "Da Nang"
    with pytest.raises(ValueError):
        pl.normalise_province("Mars")


def test_clean_row():
    row = {"order_code": "SPX1", "order_date": "09/06/2026", "buyer_email": " BUYER15@GMAIL.COM",
           "province": "HCMC", "product_name": "Rice Cooker ", "quantity": "2", "unit_price": "1.290.000đ",
           "status": "Completed"}
    assert pl.clean_row(row) == ("SPX1", "2026-06-09", "buyer15@gmail.com", "Ho Chi Minh City", "Rice Cooker",
                                 2, 1290000, "completed")
    with pytest.raises(ValueError):
        pl.clean_row({**row, "quantity": "0"})
    with pytest.raises(ValueError):
        pl.clean_row({**row, "status": "Lost"})


# ---------------------------------------------------------------- loading
@pytest.fixture
def conn():
    c = sqlite3.connect(":memory:")
    pl.create_schema(c)
    pl.load_csv(c)
    return c


def test_load_csv_counts():
    c = sqlite3.connect(":memory:")
    pl.create_schema(c)
    assert pl.load_csv(c) == (45, 3)
    assert c.execute("SELECT COUNT(*) FROM marketplace_orders").fetchone()[0] == 45
    provinces = {r[0] for r in c.execute("SELECT DISTINCT province FROM marketplace_orders")}
    assert provinces <= set(pl.PROVINCES.values())


def test_load_csv_is_one_transaction(tmp_path):
    """If a row breaks a database rule halfway, nothing should be saved (executemany inside `with conn`)."""
    src = list(csv.DictReader(open(pl.CSV_PATH, encoding="utf-8", newline="")))
    rows = src[:5] + [src[0]]                       # duplicate order_code -> PRIMARY KEY violation
    path = tmp_path / "dup.csv"
    with open(path, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(src[0]))
        w.writeheader()
        w.writerows(rows)
    c = sqlite3.connect(":memory:")
    pl.create_schema(c)
    with pytest.raises(sqlite3.IntegrityError):
        pl.load_csv(c, path)
    assert c.execute("SELECT COUNT(*) FROM marketplace_orders").fetchone()[0] == 0


# ---------------------------------------------------------------- SQL analysis
@pytest.mark.parametrize("name", list(EXPECTED))
def test_named_queries(conn, name):
    columns, rows = pl.run_named_query(conn, name)
    assert [c.lower() for c in columns] == [c.lower() for c in EXPECTED[name]["columns"]]
    want = EXPECTED[name]["rows"]
    assert len(rows) == len(want), f"{name}: {len(rows)} rows, expected {len(want)}"
    for got, exp in zip(rows, want):
        assert all(math.isclose(g, e, abs_tol=0.006) if isinstance(e, (int, float)) and isinstance(g, (int, float))
                   else g == e for g, e in zip(got, exp)), f"{name}: expected {exp}, got {got}"


# ---------------------------------------------------------------- reporting
def test_to_markdown_table():
    assert pl.to_markdown_table(["a", "b"], [(1, "x"), (2.0, None)]) == \
        "| a | b |\n| --- | --- |\n| 1 | x |\n| 2 |  |"


def test_export_csv(tmp_path):
    path = tmp_path / "sub" / "out.csv"
    pl.export_csv(["province", "revenue"], [("Ha Noi", 100)], path)
    assert path.read_text(encoding="utf-8").splitlines() == ["province,revenue", "Ha Noi,100"]


def test_build_report(conn):
    report = pl.build_report(conn)
    assert report.startswith("# Marketplace report: June 2026")
    for title, _ in pl.REPORT_SECTIONS:
        assert f"## {title}" in report
    assert report.count("| --- |") >= len(pl.REPORT_SECTIONS)
