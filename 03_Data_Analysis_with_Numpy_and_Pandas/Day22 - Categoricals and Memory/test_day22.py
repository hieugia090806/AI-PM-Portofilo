"""Tests for Day 22. Run: python -m pytest -v"""
import numpy as np
import pandas as pd
import pytest

import categoricals as m
from checker import Expected
from vinashop import load

E = Expected(__file__)


@pytest.fixture
def orders():
    return load("orders")


def test_memory_mb(orders):
    mb = m.memory_mb(orders)
    assert isinstance(mb, float) and mb > 0
    assert mb == round(orders.memory_usage(deep=True).sum() / 1e6, 4)


def test_to_category(orders):
    out = m.to_category(orders, ["status", "channel"])
    assert isinstance(out["status"].dtype, pd.CategoricalDtype) and not isinstance(orders["status"].dtype, pd.CategoricalDtype)
    assert m.memory_mb(out) < m.memory_mb(orders)


def test_ordered_status(orders):
    s = m.ordered_status(orders)
    assert s.cat.ordered and list(s.cat.categories) == m.STATUS_ORDER


def test_not_yet_delivered(orders):
    out = m.not_yet_delivered(orders)
    assert set(out["status"]) == {"pending", "shipped"}
    E.check("not_yet_delivered", out["order_id"])


def test_status_counts_all(orders):
    out = m.status_counts_all(orders.query("status != 'returned'"))
    assert list(out.index) == m.STATUS_ORDER and out["returned"] == 0
    E.check("status_counts_all", out)


def test_downcast(orders):
    out = m.downcast(load("order_items"))
    assert out["quantity"].dtype == np.int8 and out["discount"].dtype == np.float32


def test_optimise():
    events = load("events")
    opt, saving = m.optimise(events)
    assert isinstance(opt["event_type"].dtype, pd.CategoricalDtype)
    assert saving > 20
    customers, _ = m.optimise(load("customers"))
    assert isinstance(customers["last_name"].dtype, pd.CategoricalDtype)
    assert not isinstance(customers["email"].dtype, pd.CategoricalDtype), "almost-unique text should stay text"
