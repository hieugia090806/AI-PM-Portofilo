"""Tests for Day 11. Run: python -m pytest -v"""
import numpy as np
import pytest

import derivatives as m
from checker import Expected

E = Expected(__file__)


def test_differences():
    f = lambda x: x ** 3
    assert m.forward_difference(f, 2.0, 1e-6) == pytest.approx(12, rel=1e-5)
    assert m.central_difference(f, 2.0) == pytest.approx(12, rel=1e-9)
    assert m.forward_difference(f, 2.0, 0.1) == pytest.approx(12.61)
    assert m.central_difference(f, 2.0, 0.1) == pytest.approx(12.01)


def test_error_table():
    hs = [1e-1, 1e-2, 1e-3]
    t = m.error_table(np.exp, np.exp, 0.5, hs)
    assert t.shape == (3, 2)
    assert (t[:, 1] < t[:, 0]).all()                 # central is more accurate
    assert t[0, 1] / t[1, 1] == pytest.approx(100, rel=0.05)   # error ~ h²
    E.check("errors", t)


def test_second_derivative():
    assert m.second_derivative(lambda x: x ** 3, 2.0) == pytest.approx(12, rel=1e-5)
    assert m.second_derivative(np.sin, 0.3) == pytest.approx(-np.sin(0.3), rel=1e-5)


def test_tangent_line():
    slope, intercept = m.tangent_line(lambda x: x ** 2, 3.0)
    assert slope == pytest.approx(6)
    assert intercept == pytest.approx(-9)


def test_newton_root():
    assert m.newton_root(lambda x: x ** 2 - 2, 1.0) == pytest.approx(np.sqrt(2), abs=1e-10)
    assert m.newton_root(np.cos, 1.0) == pytest.approx(np.pi / 2, abs=1e-10)
    with pytest.raises(RuntimeError):
        m.newton_root(lambda x: x ** 2 + 1, 0.5, max_iter=30)        # no real root


def test_best_price():
    p = m.best_price(18, 500, 10)
    assert p == pytest.approx((500 / 10 + 18) / 2, abs=1e-6)
    E.check("best_price_other", m.best_price(12.5, 900, 25))
