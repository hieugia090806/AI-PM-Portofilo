"""Tests for Day 29. Run: python -m pytest -v"""
import sqlite3

import pandas as pd
import pytest

import sql_pandas as m
from checker import Expected
from vinashop import load

E = Expected(__file__)
TABLES = ["customers", "orders", "payments", "products", "order_items"]


@pytest.fixture
def conn():
    c = sqlite3.connect(":memory:")
    for t in TABLES:
        load(t).to_sql(t, c, index=False)
    yield c
    c.close()


def test_load_tables():
    c = sqlite3.connect(":memory:")
    names = m.load_tables(c, {t: load(t) for t in ["orders", "cities"]})
    assert names == ["cities", "orders"]
    assert c.execute("SELECT COUNT(*) FROM orders").fetchone()[0] == 300
    assert m.load_tables(c, {"cities": load("cities")}) == ["cities", "orders"], "replace, do not fail"


def test_query_with_params(conn):
    out = m.query(conn, "SELECT name, price FROM products WHERE price > ? ORDER BY price DESC", (15_000_000,))
    assert list(out.columns) == ["name", "price"] and len(out) == 4


def test_sql_and_pandas_agree(conn):
    sql = m.revenue_by_channel_sql(conn)
    pdf = m.revenue_by_channel_pandas(load("orders"), load("payments"))
    pd.testing.assert_frame_equal(sql, pdf, check_dtype=False)
    E.check("revenue_by_channel", sql)


def test_orders_of_customer(conn):
    out = m.orders_of_customer(conn, 11)
    assert len(out) == 21
    E.check("orders_of_customer", out)
    assert m.orders_of_customer(conn, "11 OR 1=1").empty, "parameters stop SQL injection"


def test_save_summary(conn):
    summary = pd.DataFrame({"status": ["a", "b"], "orders": [1, 2]})
    assert m.save_summary(conn, summary, "status_summary") == 2
    assert m.save_summary(conn, summary.head(1), "status_summary") == 1


def test_heavy_sql_light_pandas(conn):
    out = m.heavy_sql_light_pandas(conn)
    assert len(out) == 52 and out["spend_quartile"].iloc[0] == 1
    E.check("spend_quartiles", out)
