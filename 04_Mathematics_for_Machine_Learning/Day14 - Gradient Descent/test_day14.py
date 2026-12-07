"""Tests for Day 14. Run: python -m pytest -v"""
import numpy as np
import pytest

import gradient_descent as m
from checker import Expected

E = Expected(__file__)

f = lambda x: float(x @ x)
g = lambda x: 2 * x


def test_gradient_descent_basic():
    x, hist = m.gradient_descent(g, [3.0, -2.0], lr=0.1, steps=500)
    np.testing.assert_allclose(x, 0, atol=1e-7)
    np.testing.assert_allclose(hist[0], [3, -2])
    np.testing.assert_allclose(hist[1], [2.4, -1.6])
    assert len(hist) < 501                           # stopped early


def test_history_length_without_early_stop():
    _, hist = m.gradient_descent(g, [1.0], lr=0.01, steps=10)
    assert hist.shape == (11, 1)


def test_divergence():
    _, good = m.gradient_descent(g, [1.0, 1.0], lr=0.4, steps=100)
    _, bad = m.gradient_descent(g, [1.0, 1.0], lr=1.5, steps=100)
    assert not m.has_diverged(good)
    assert m.has_diverged(bad)
    assert m.has_diverged(np.array([[1.0], [np.nan]]))


def test_best_learning_rate():
    assert m.best_learning_rate(f, g, [3.0, -2.0], [0.001, 0.01, 0.5, 1.5], steps=20) == 0.5


def test_rosenbrock():
    assert m.rosenbrock([1.0, 1.0]) == 0
    p = np.array([-1.2, 1.0])
    h = 1e-6
    num = [(m.rosenbrock(p + e) - m.rosenbrock(p - e)) / (2 * h) for e in np.eye(2) * h]
    np.testing.assert_allclose(m.rosenbrock_grad(p), num, rtol=1e-6)
    x, _ = m.gradient_descent(m.rosenbrock_grad, [-1.5, 2.0], lr=0.001, steps=50000)
    np.testing.assert_allclose(x, [1, 1], atol=1e-3)


def test_hub():
    h = m.best_hub(m.POINTS, m.ORDERS)
    exact = (m.ORDERS[:, None] * m.POINTS).sum(axis=0) / m.ORDERS.sum()
    np.testing.assert_allclose(h, exact, atol=1e-6)
    assert m.hub_cost(h, m.POINTS, m.ORDERS) < m.hub_cost(np.zeros(2), m.POINTS, m.ORDERS)
    np.testing.assert_allclose(m.hub_grad(exact, m.POINTS, m.ORDERS), 0, atol=1e-9)
    E.check("hub", h)
    E.check("cost_at_origin", m.hub_cost(np.zeros(2), m.POINTS, m.ORDERS))
