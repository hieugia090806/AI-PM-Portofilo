"""Tests for Day 12. Run: python -m pytest -v"""
import numpy as np
import pytest

import gradients as m
from checker import Expected

E = Expected(__file__)


def test_numerical_gradient():
    f = lambda p: p[0] ** 2 * p[1] + np.sin(p[1])
    g = m.numerical_gradient(f, np.array([1.5, 0.5]))
    np.testing.assert_allclose(g, [2 * 1.5 * 0.5, 1.5 ** 2 + np.cos(0.5)], rtol=1e-8)
    E.check("mountain_grad", m.numerical_gradient(m.mountain, np.array([0.5, 0.0])))


def test_gradient_check():
    assert m.gradient_check([1.0, 2.0], [1.0, 2.0]) == 0
    assert m.gradient_check([1.0, 0.0], [-1.0, 0.0]) == pytest.approx(1)
    assert m.gradient_check([0.0], [0.0]) == 0


def test_quadratic_gradient():
    A = np.array([[3.0, 1.0], [1.0, 2.0]])
    b = np.array([1.0, -1.0])
    x = np.array([0.3, -0.7])
    f = lambda v: 0.5 * v @ A @ v - b @ v
    assert m.gradient_check(m.quadratic_gradient(A, b, x), m.numerical_gradient(f, x)) < 1e-8


def test_mse_gradient():
    rng = np.random.default_rng(12)
    X, y, w = rng.normal(size=(50, 3)), rng.normal(size=50), rng.normal(size=3)
    loss = lambda v: np.mean((X @ v - y) ** 2)
    g = m.mse_gradient(w, X, y)
    assert m.gradient_check(g, m.numerical_gradient(loss, w)) < 1e-8
    E.check("mse_grad", g)


def test_directional_and_steepest():
    f = lambda p: 3 * p[0] + 4 * p[1]
    assert m.directional_derivative(f, np.zeros(2), [1, 0]) == pytest.approx(3)
    assert m.directional_derivative(f, np.zeros(2), [10, 0]) == pytest.approx(3)   # normalised
    np.testing.assert_allclose(m.steepest_ascent(f, np.zeros(2)), [0.6, 0.8])
    top = np.array([2.0, 1.0])
    assert np.linalg.norm(m.numerical_gradient(m.mountain, top)) < 1e-3    # flat at the peak


def test_jacobian():
    F = lambda p: np.array([p[0] * p[1], p[0] + p[1] ** 2, np.exp(p[0])])
    J = m.numerical_jacobian(F, np.array([1.0, 2.0]))
    np.testing.assert_allclose(J, [[2, 1], [1, 4], [np.e, 0]], rtol=1e-7, atol=1e-9)
