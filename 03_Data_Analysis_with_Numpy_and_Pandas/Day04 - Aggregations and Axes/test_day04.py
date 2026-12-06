"""Tests for Day 04. Run: python -m pytest -v"""
import numpy as np
import pytest

import aggregations as m
from checker import Expected

E = Expected(__file__)


@pytest.fixture
def sales():
    rng = np.random.default_rng(4)
    season = np.array([0.9, 0.8, 1.0, 1.0, 1.05, 0.95, 1.0, 1.1, 1.0, 1.05, 1.2, 1.4])
    size = np.array([[1.6], [1.0], [0.7], [1.2], [0.85], [1.05]])
    return np.round(500 * size * season + rng.normal(0, 40, (6, 12)), 1)


def test_totals(sales):
    assert m.total_per_store(sales).shape == (6,)
    assert m.total_per_month(sales).shape == (12,)
    E.check("total_per_store", m.total_per_store(sales))
    E.check("total_per_month", m.total_per_month(sales))


def test_best_month(sales):
    E.check("best_month_per_store", m.best_month_per_store(sales))


def test_stores_above_average(sales):
    E.check("stores_above_average", m.stores_above_average(sales))


def test_running_total(sales):
    rt = m.running_total(sales)
    np.testing.assert_allclose(rt[:, -1], sales.sum(axis=1))
    E.check("running_total", rt)


def test_month_over_month(sales):
    g = m.month_over_month_pct(sales)
    assert g.shape == (6, 11)
    E.check("month_over_month_pct", g)


def test_summary(sales):
    E.check("summary", m.summary(sales))


def test_top_k(sales):
    E.check("top_k_stores", m.top_k_stores(sales, 3))


def test_share(sales):
    share = m.share_of_company(sales)
    assert abs(share.sum() - 100) < 0.5
    E.check("share_of_company", share)
