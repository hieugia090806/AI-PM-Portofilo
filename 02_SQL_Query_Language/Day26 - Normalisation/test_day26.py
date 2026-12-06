"""Tests for Day 26. Run: python -m pytest -v

The expected results are computed in Python from raw_sales, independently of your SQL.
"""
from collections import defaultdict
from pathlib import Path

import pytest

from sqlcheck import fresh_db, get_sql, run_query, run_script

DAY = Path(__file__).parent
ORDER = ["create_tables", "clean_raw", "load_customers", "load_products", "load_orders", "load_order_lines"]
CITY = {"HCM": "Ho Chi Minh City", "HCMC": "Ho Chi Minh City", "HO CHI MINH CITY": "Ho Chi Minh City",
        "HN": "Ha Noi", "HANOI": "Ha Noi", "HA NOI": "Ha Noi"}


def db_after(name):
    conn = fresh_db(DAY)
    for block in ORDER[: ORDER.index(name) + 1]:
        run_script(conn, DAY, block)
    return conn


@pytest.fixture(scope="module")
def raw():
    rows = fresh_db(DAY).execute("SELECT order_ref, customer_email, city, product, unit_price, quantity FROM raw_sales").fetchall()
    clean = []
    for ref, email, city, product, price, qty in rows:
        city = CITY.get(city.strip().upper(), city.strip())
        clean.append((ref, email.strip().lower(), city, product.strip(), price, qty))
    return clean


def test_create_tables():
    conn = db_after("create_tables")
    cols = {t: [r[1] for r in conn.execute(f"PRAGMA table_info({t})")]
            for t in ["n_customers", "n_products", "n_orders", "n_order_lines"]}
    assert cols == {"n_customers": ["customer_id", "email", "name", "city"],
                    "n_products": ["product_id", "name", "category", "unit_price"],
                    "n_orders": ["order_ref", "customer_id", "order_date"],
                    "n_order_lines": ["order_ref", "product_id", "quantity"]}
    fks = {r[2] for r in conn.execute("PRAGMA foreign_key_list(n_order_lines)")}
    assert fks == {"n_orders", "n_products"}


def test_clean_raw(raw):
    conn = db_after("clean_raw")
    got = conn.execute("SELECT order_ref, customer_email, city, product, unit_price, quantity FROM raw_sales").fetchall()
    assert got == raw
    assert {r[0] for r in conn.execute("SELECT DISTINCT city FROM raw_sales")} == {"Ho Chi Minh City", "Ha Noi", "Da Nang", "Can Tho"}


def test_load_customers(raw):
    conn = db_after("load_customers")
    emails = {r[1] for r in raw}
    rows = conn.execute("SELECT email, city FROM n_customers").fetchall()
    assert len(rows) == len(emails) and {r[0] for r in rows} == emails
    assert {email: city for email, city in rows} == {r[1]: r[2] for r in raw}


def test_load_products(raw):
    conn = db_after("load_products")
    rows = dict(conn.execute("SELECT name, unit_price FROM n_products"))
    assert rows == {r[3]: r[4] for r in raw}


def test_load_orders(raw):
    conn = db_after("load_orders")
    owner = {r[0]: r[1] for r in raw}
    rows = conn.execute("SELECT o.order_ref, c.email FROM n_orders o JOIN n_customers c USING (customer_id)").fetchall()
    assert dict(rows) == owner


def test_load_order_lines_and_integrity(raw):
    conn = db_after("load_order_lines")
    qty = defaultdict(int)
    for ref, _, _, product, _, q in raw:
        qty[(ref, product)] += q
    rows = conn.execute("SELECT l.order_ref, p.name, l.quantity FROM n_order_lines l JOIN n_products p USING (product_id)").fetchall()
    assert {(r[0], r[1]): r[2] for r in rows} == dict(qty)
    assert conn.execute("PRAGMA foreign_key_check").fetchall() == []


def test_revenue_by_city(raw):
    conn = db_after("load_order_lines")
    columns, rows = run_query(conn, get_sql(DAY, "revenue_by_city"))
    assert [c.lower() for c in columns] == ["city", "revenue"]
    want = defaultdict(int)
    for _, _, city, _, price, q in raw:
        want[city] += price * q
    assert rows == sorted(want.items(), key=lambda kv: -kv[1])
