"""Tests for Day 10. Run: python -m pytest -v"""
import pandas as pd
import pytest

import explore as m
from checker import Expected
from vinashop import load, path

E = Expected(__file__)


@pytest.fixture
def orders():
    return load("orders")


def test_read_orders():
    df = m.read_orders(path("orders.csv"))
    assert df.shape == (300, 7)
    assert pd.api.types.is_datetime64_any_dtype(df["order_date"])


def test_read_customers_keep_phone():
    df = m.read_customers_keep_phone(path("customers.csv"))
    phones = df["phone"].dropna()
    assert len(phones) > 0 and phones.str.startswith("0").all() and phones.str.len().eq(10).all()


def test_read_columns():
    df = m.read_columns(path("products.csv"), ["name", "price"])
    assert list(df.columns) == ["name", "price"] and len(df) == 36


def test_missing_report():
    E.check("missing_customers", m.missing_report(load("customers")))
    assert m.missing_report(load("cities")).empty


def test_status_counts(orders):
    E.check("status_counts", m.status_counts(orders))
    E.check("status_shares", m.status_shares(orders))


def test_price_summary():
    E.check("price_summary", m.price_summary(load("products")))


def test_date_range(orders):
    first, last = m.date_range_of(orders)
    assert first < last
    E.check("date_range", [first, last])


def test_save_status_report(orders, tmp_path):
    out = tmp_path / "status.csv"
    m.save_status_report(orders, out)
    back = pd.read_csv(out)
    assert list(back.columns) == ["status", "orders"]
    assert back["orders"].sum() == 300 and back["orders"].is_monotonic_decreasing
