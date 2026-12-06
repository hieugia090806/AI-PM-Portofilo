"""Tests for Day 23. Run: python -m pytest -v"""
import inspect

import pytest

import chaining as m
from checker import Expected
from vinashop import load

E = Expected(__file__)


@pytest.fixture
def orders():
    return load("orders")


def test_only_valid(orders):
    out = m.only_valid(orders)
    assert (out["status"] != "cancelled").all() and len(out) == 273


def test_add_month(orders):
    out = m.add_month(orders)
    assert "month" not in orders.columns and out["month"].iloc[0][:2] == "20"


def test_add_item_revenue(orders):
    out = m.add_item_revenue(orders, load("order_items"))
    assert len(out) == 300 and (out["item_revenue"] > 0).all()
    E.check("item_revenue_head", out[["order_id", "item_revenue"]].head(8))


def test_build_monthly_report_uses_pipe(orders):
    src = inspect.getsource(m.build_monthly_report).split('"""')[-1]
    assert src.count(".pipe(") >= 4, "use .pipe for every step"
    report = m.build_monthly_report(orders, load("order_items"))
    assert list(report.columns) == ["orders", "customers", "revenue"] and len(report) == 18
    E.check("monthly_report", report)


def test_top_months(orders):
    E.check("top_months", m.top_months(m.build_monthly_report(orders, load("order_items"))))
