"""Tests for Day 14. Run: python -m pytest -v"""
import pandas as pd
import pytest

import dates as m
from checker import Expected
from vinashop import load

E = Expected(__file__)


@pytest.fixture
def orders():
    return load("orders")


def test_add_date_parts(orders):
    out = m.add_date_parts(orders)
    assert {"year", "month", "weekday", "is_weekend"} <= set(out.columns)
    E.check("date_parts_head", out[["order_date", "year", "month", "weekday", "is_weekend"]].head(10))


def test_orders_per_weekday(orders):
    out = m.orders_per_weekday(orders)
    assert list(out.index) == m.WEEKDAYS and out.sum() == 300
    E.check("orders_per_weekday", out)


def test_orders_per_month(orders):
    out = m.orders_per_month(orders)
    assert out.index[0] == "2025-01" and len(out) == 18
    E.check("orders_per_month", out)


def test_payment_hours():
    E.check("payment_hours", m.payment_hours(load("payments")))


def test_days_since_signup():
    out = m.days_since_signup(load("customers"))
    assert pd.api.types.is_integer_dtype(out)
    E.check("days_since_signup", out)


def test_recent_orders(orders):
    E.check("recent_orders", m.recent_orders(orders, 14)["order_id"])


def test_due_dates(orders):
    out = m.due_dates(orders.head(10))
    assert (out.dt.dayofweek < 5).all(), "due dates must be weekdays"
    E.check("due_dates", out)


def test_calendar():
    c = m.calendar("2026-02-25", "2026-03-02")
    assert isinstance(c, pd.DatetimeIndex) and len(c) == 6


def test_daily_orders_with_zeros(orders):
    out = m.daily_orders_with_zeros(orders, "2026-06-01", "2026-06-30")
    assert len(out) == 30 and (out == 0).any()
    E.check("daily_orders", out)
