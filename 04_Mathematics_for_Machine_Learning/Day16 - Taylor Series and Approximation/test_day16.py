"""Tests for Day 16. Run: python -m pytest -v"""
import math

import numpy as np
import pytest

import taylor as m
from checker import Expected

E = Expected(__file__)


def test_exp_taylor():
    assert m.exp_taylor(1.0, 1) == pytest.approx(1)
    assert m.exp_taylor(1.0, 3) == pytest.approx(2.5)
    assert m.exp_taylor(2.0, 30) == pytest.approx(math.exp(2))


def test_sin_taylor():
    assert m.sin_taylor(0.5, 1) == pytest.approx(0.5)
    assert m.sin_taylor(0.5, 2) == pytest.approx(0.5 - 0.125 / 6)
    assert m.sin_taylor(2.0, 15) == pytest.approx(math.sin(2))


def test_terms_needed():
    n1 = m.terms_needed(m.exp_taylor, math.exp, 1.0)
    n10 = m.terms_needed(m.exp_taylor, math.exp, 10.0, tol=1e-8 * math.exp(10))
    assert n1 < n10
    E.check("terms", [n1, n10, m.terms_needed(m.sin_taylor, math.sin, 3.0)])


def test_approximations():
    f = np.exp
    assert m.linear_approx(f, 0.0, 0.1) == pytest.approx(1.1)
    assert m.quadratic_approx(f, 0.0, 0.1) == pytest.approx(1.105, rel=1e-6)
    err1 = abs(m.linear_approx(f, 0.0, 0.3) - np.exp(0.3))
    err2 = abs(m.quadratic_approx(f, 0.0, 0.3) - np.exp(0.3))
    assert err2 < err1


def test_newton_exact_on_parabola():
    x, steps = m.newton_minimize(lambda w: 2 * (w - 4) ** 2 + 1, 0.0)
    assert x == pytest.approx(4, abs=1e-6)
    assert steps <= 3


def test_newton_beats_gradient_descent():
    loss = lambda w: (w - 3) ** 2 + 0.5 * np.cos(w)
    xn, sn = m.newton_minimize(loss, 2.0)
    xg, sg = m.gd_minimize(loss, 2.0, lr=0.05)
    assert xn == pytest.approx(xg, abs=1e-5)
    assert sn * 10 < sg
    E.check("minimum", round(xn, 6))
