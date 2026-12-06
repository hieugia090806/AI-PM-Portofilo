"""Tests for Day 25. Run: python -m pytest -v"""
import pandas as pd
import pytest

import stats_outliers as m
from checker import Expected
from vinashop import load

E = Expected(__file__)


@pytest.fixture
def payments():
    return load("payments")


def test_iqr_bounds():
    assert m.iqr_bounds(pd.Series([1, 2, 3, 4, 5, 6, 7, 8])) == (-2.5, 11.5)


def test_iqr_outliers(payments):
    out = m.iqr_outliers(payments, "amount")
    low, high = m.iqr_bounds(payments["amount"])
    assert ((out["amount"] < low) | (out["amount"] > high)).all()
    E.check("iqr_outlier_ids", out["payment_id"])


def test_zscore_outliers():
    s = pd.Series([10] * 50 + [11] * 50 + [500])
    out = m.zscore_outliers(s)
    assert out.tolist() == [500]


def test_winsorize(payments):
    w = m.winsorize(payments["amount"])
    assert w.max() == payments["amount"].quantile(0.95) and len(w) == len(payments)


def test_skew(payments):
    out = m.skew_before_after_log(payments["amount"])
    assert out["skew"] > 1 and abs(out["skew_log"]) < out["skew"]
    E.check("skew", out)


def test_amount_by_channel(payments):
    E.check("amount_by_channel", m.amount_by_channel(payments, load("orders")))


def test_price_correlations():
    c = m.price_correlations(load("products"))
    assert c.loc["price", "cost"] > 0.95
    E.check("correlations", c)


def test_compare_mean_median(payments):
    out = m.compare_mean_median(payments["amount"])
    assert out["mean_minus_median"] > 0
    E.check("mean_median", out)
