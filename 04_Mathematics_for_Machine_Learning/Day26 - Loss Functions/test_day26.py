"""Tests for Day 26. Run: python -m pytest -v"""
import numpy as np
import pytest

import losses as m
from checker import Expected

E = Expected(__file__)


def test_regression_losses():
    y, yh = np.array([1.0, 2.0, 3.0]), np.array([1.0, 4.0, 2.0])
    assert m.mse(y, yh) == pytest.approx(5 / 3)
    assert m.mae(y, yh) == pytest.approx(1)
    assert m.huber(y, yh, 1.0) == pytest.approx((0 + 1.5 + 0.5) / 3)
    assert m.huber(y, yh, 10.0) == pytest.approx(m.mse(y, yh) / 2)     # huge delta: half the MSE


def test_mse_gradient():
    y, yh = np.array([1.0, 2.0]), np.array([3.0, 2.5])
    g = m.mse_gradient(y, yh)
    h = 1e-6
    num = [(m.mse(y, yh + e) - m.mse(y, yh - e)) / (2 * h) for e in np.eye(2) * h]
    np.testing.assert_allclose(g, num, rtol=1e-6)


def test_best_constants():
    grid = np.linspace(0, 10, 10001)
    c_mse = m.best_constant(m.PRICES, m.mse, grid)
    c_mae = m.best_constant(m.PRICES, m.mae, grid)
    c_hub = m.best_constant(m.PRICES, m.huber, grid)
    assert c_mse == pytest.approx(m.PRICES.mean(), abs=1e-3)
    assert 2.3 <= c_mae <= 2.4                                     # any median between the middle values
    assert c_mae < c_hub < c_mse
    E.check("huber_constant", c_hub)


def test_one_hot():
    np.testing.assert_allclose(m.one_hot([2, 0], 3), [[0, 0, 1], [1, 0, 0]])


def test_softmax():
    P = m.softmax(np.array([[1.0, 2.0, 3.0], [1000.0, 1000.0, 1000.0]]))
    np.testing.assert_allclose(P.sum(axis=1), 1)
    np.testing.assert_allclose(P[1], 1 / 3)
    assert np.isfinite(m.softmax(np.array([[1e4, -1e4]]))).all()
    E.check("softmax", P[0])


def test_cross_entropy_and_gradient():
    assert m.cross_entropy([0], np.array([[1.0, 0.0]])) == pytest.approx(0)
    assert m.cross_entropy([1], np.array([[1.0, 0.0]])) == pytest.approx(-np.log(1e-12))
    rng = np.random.default_rng(26)
    Z, labels = rng.normal(size=(5, 4)), np.array([0, 3, 1, 1, 2])
    G = m.softmax_cross_entropy_gradient(Z, labels)
    h, num = 1e-6, np.zeros_like(Z)
    for i in range(5):
        for j in range(4):
            E_ = np.zeros_like(Z)
            E_[i, j] = h
            num[i, j] = (m.cross_entropy(labels, m.softmax(Z + E_)) - m.cross_entropy(labels, m.softmax(Z - E_))) / (2 * h)
    np.testing.assert_allclose(G, num, atol=1e-8)
