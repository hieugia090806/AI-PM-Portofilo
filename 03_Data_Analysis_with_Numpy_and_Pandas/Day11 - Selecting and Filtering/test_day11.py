"""Tests for Day 11. Run: python -m pytest -v"""
import pytest

import filtering as m
from checker import Expected
from vinashop import load

E = Expected(__file__)


@pytest.fixture
def products():
    return load("products")


@pytest.fixture
def orders():
    return load("orders")


def test_expensive(products):
    E.check("expensive_products", m.expensive_products(products, 10_000_000))


def test_first_rows_cols(products):
    out = m.first_rows_cols(products, 3, 2)
    assert out.shape == (3, 2) and list(out.columns) == ["product_id", "name"]


def test_active_in_categories(products):
    E.check("active_in_categories", m.active_in_categories(products, [5, 6]))


def test_orders_between(orders):
    out = m.orders_between(orders, "2026-06-01", "2026-06-30")
    assert out["order_date"].min() >= __import__("pandas").Timestamp("2026-06-01")
    E.check("orders_between", m.orders_between(orders, "2026-06-01", "2026-06-30")["order_id"])


def test_query(orders):
    E.check("delivered_store_orders", m.delivered_store_orders(orders)["order_id"])


def test_open_orders(orders):
    E.check("open_orders", m.open_orders(orders)[["order_id", "status"]])


def test_top_n(products):
    E.check("top_n_stock", m.top_n(products, "stock", 4)[["name", "stock"]])


def test_missing_contact():
    E.check("missing_contact", m.missing_contact(load("customers")))


def test_with_new_price(products):
    out = m.with_new_price(products, 10, 199_000)
    assert out.loc[out["product_id"] == 10, "price"].item() == 199_000
    assert products.loc[products["product_id"] == 10, "price"].item() == 290_000, "the input must not change"
