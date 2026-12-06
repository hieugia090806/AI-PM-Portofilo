"""Tests for Day 16. Run: python -m pytest -v"""
import pandas as pd
import pytest

import merging as m
from checker import Expected
from vinashop import load

E = Expected(__file__)


def test_orders_with_customer():
    out = m.orders_with_customer(load("orders"), load("customers"))
    assert len(out) == 300
    E.check("orders_with_customer_head", out.head(10))


def test_products_with_category():
    out = m.products_with_category(load("products"), load("categories"))
    assert list(out.columns) == ["product", "category"]
    E.check("products_with_category", out)


def test_customers_without_orders():
    out = m.customers_without_orders(load("customers"), load("orders"))
    assert "_merge" not in out.columns
    E.check("customers_without_orders", out)


def test_revenue_by_region():
    out = m.revenue_by_region(load("payments"), load("orders"), load("customers"), load("cities"))
    assert out.sum() == load("payments")["amount"].sum()
    E.check("revenue_by_region", out)


def test_items_with_products_validates():
    items = load("order_items")
    out = m.items_with_products(items, load("products"))
    assert len(out) == len(items) and "list_price" in out.columns
    dup = pd.concat([load("products"), load("products").head(1)])
    with pytest.raises(pd.errors.MergeError):
        m.items_with_products(items, dup)


def test_stack_monthly_files():
    o = load("orders")
    parts = [o[o.order_date.dt.month == k] for k in (1, 2, 3)]
    out = m.stack_monthly_files(parts)
    assert list(out.index) == list(range(len(out))) and len(out) == sum(len(p) for p in parts)


def test_fan_out_demo():
    out = m.fan_out_demo(load("orders"), load("payments"), load("order_items"))
    assert out["inflated"] > out["correct"]
    E.check("fan_out_demo", out)
