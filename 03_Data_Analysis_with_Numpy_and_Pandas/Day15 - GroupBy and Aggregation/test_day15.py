"""Tests for Day 15. Run: python -m pytest -v"""
import pytest

import grouping as m
from checker import Expected
from vinashop import load

E = Expected(__file__)


@pytest.fixture
def orders():
    return load("orders")


def test_orders_per_channel(orders):
    E.check("orders_per_channel", m.orders_per_channel(orders))


def test_revenue_by_method():
    E.check("revenue_by_method", m.revenue_by_method(load("payments")))


def test_category_price_stats():
    out = m.category_price_stats(load("products"))
    assert list(out.columns) == ["products", "min_price", "max_price", "avg_price"]
    E.check("category_price_stats", out)


def test_customer_order_stats(orders):
    out = m.customer_order_stats(orders)
    assert len(out) == 52 and out.index.name == "customer_id"
    E.check("customer_order_stats", out)


def test_line_share():
    out = m.line_share_of_order(load("order_items"))
    assert abs(out.groupby("order_id")["share"].sum() - 1).max() < 0.01
    E.check("line_share_head", out.head(10))


def test_priciest_per_category():
    E.check("priciest_per_category", m.priciest_per_category(load("products")))


def test_frequent_customers(orders):
    out = m.frequent_customers(orders)
    assert out.groupby("customer_id").size().min() >= 10
    E.check("frequent_customers_ids", sorted(out["customer_id"].unique().tolist()))


def test_channel_status_table(orders):
    t = m.channel_status_table(orders)
    assert t.values.sum() == 300
    E.check("channel_status_table", t)
