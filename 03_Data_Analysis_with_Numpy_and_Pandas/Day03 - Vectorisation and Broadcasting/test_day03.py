"""Tests for Day 03. Run: python -m pytest -v"""
import inspect
import warnings

import numpy as np

import broadcasting as m
from checker import Expected

E = Expected(__file__)
PRICES = np.array([290_000, 1_290_000, 9_490_000, 19_990_000])


def test_no_loops():
    for name, func in inspect.getmembers(m, inspect.isfunction):
        src = inspect.getsource(func)
        assert "for " not in src.split('"""')[-1] and "while " not in src, f"{name} uses a loop: vectorise it!"


def test_vnd_to_usd():
    E.check("vnd_to_usd", m.vnd_to_usd(PRICES))
    E.check("vnd_to_usd_rate", m.vnd_to_usd(PRICES, rate=26_000))


def test_apply_discounts():
    E.check("apply_discounts", m.apply_discounts(PRICES, np.array([0, 0.1, 0.15, 0.05])))


def test_price_table():
    t = m.price_table(PRICES, np.array([0.8, 1.0, 1.25]))
    assert t.shape == (4, 3)
    E.check("price_table", t)


def test_row_shares():
    sales = np.array([[10, 30, 60], [5, 5, 10], [1, 1, 2]], dtype=float)
    out = m.row_shares(sales)
    np.testing.assert_allclose(out.sum(axis=1), 1)
    E.check("row_shares", out)


def test_centre_columns():
    data = np.array([[1, 10], [2, 20], [3, 60]], dtype=float)
    out = m.centre_columns(data)
    np.testing.assert_allclose(out.mean(axis=0), 0, atol=1e-12)
    E.check("centre_columns", out)


def test_distance_matrix():
    pts = np.array([[0, 0], [3, 4], [6, 8], [0, 1]], dtype=float)
    d = m.distance_matrix(pts)
    assert d.shape == (4, 4)
    np.testing.assert_allclose(d, d.T)
    assert d[0, 1] == 5
    E.check("distance_matrix", d)


def test_savings_growth():
    E.check("savings_growth", m.savings_growth(10_000_000, 0.06, 5))


def test_safe_divide():
    with warnings.catch_warnings():
        warnings.simplefilter("error")
        out = m.safe_divide(np.array([10, 5, 0, 7]), np.array([2, 0, 0, 7]))
    assert out.tolist() == [5.0, 0.0, 0.0, 1.0]
