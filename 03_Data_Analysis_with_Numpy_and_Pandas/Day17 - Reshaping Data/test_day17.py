"""Tests for Day 17. Run: python -m pytest -v"""
import numpy as np
import pandas as pd
import pytest

import reshaping as m
from checker import Expected
from vinashop import load

E = Expected(__file__)


@pytest.fixture
def orders():
    return load("orders")


@pytest.fixture
def wide():
    return pd.DataFrame({"student": ["An", "Binh", "Chau"], "COS10009": [78, 64, np.nan],
                         "INF10025": [85, np.nan, 90], "COS30082": [92, 58, 71]})


def test_monthly_channel_pivot(orders):
    p = m.monthly_channel_pivot(orders)
    assert p.shape == (18, 3) and p.values.sum() == 300
    E.check("monthly_channel_pivot", p)


def test_pivot_to_long(orders):
    long = m.pivot_to_long(m.monthly_channel_pivot(orders))
    assert list(long.columns) == ["month", "channel", "orders"] and len(long) == 54
    E.check("pivot_to_long_head", long.head(9))


def test_status_by_channel_pct(orders):
    t = m.status_by_channel_pct(orders)
    assert (abs(t.sum(axis=1) - 100) < 0.5).all()
    E.check("status_by_channel_pct", t)


def test_region_method_revenue():
    t = m.region_method_revenue(load("payments"), load("orders"), load("customers"), load("cities"))
    assert t.loc["All", "All"] == load("payments")["amount"].sum()
    E.check("region_method_revenue", t)


def test_wide_long_round_trip(wide):
    long = m.wide_scores_to_long(wide)
    assert list(long.columns) == ["student", "unit", "score"] and len(long) == 7
    E.check("wide_to_long", long)
    back = m.long_scores_to_wide(long)
    assert back.loc["An", "COS30082"] == 92 and np.isnan(back.loc["Binh", "INF10025"])


def test_stacked_counts(orders):
    s = m.stacked_counts(orders)
    assert s.index.nlevels == 2 and (s > 0).all() and s.sum() == 300
    E.check("stacked_counts", s)
