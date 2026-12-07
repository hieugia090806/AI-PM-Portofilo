"""Tests for Day 17. Run: python -m pytest -v"""
import numpy as np
import pytest

import convexity as m
from checker import Expected

E = Expected(__file__)


def test_numerical_hessian():
    f = lambda p: p[0] ** 2 * p[1] + 3 * p[1] ** 2 + np.sin(p[0])
    x = np.array([1.0, 2.0])
    H = m.numerical_hessian(f, x)
    np.testing.assert_allclose(H, [[2 * 2 - np.sin(1), 2 * 1], [2 * 1, 6]], atol=1e-5)
    np.testing.assert_allclose(H, H.T)


def test_eigen_signs():
    assert m.eigen_signs(np.diag([1.0, 2.0])) == "positive definite"
    assert m.eigen_signs(np.diag([-1.0, -2.0])) == "negative definite"
    assert m.eigen_signs(np.diag([1.0, -2.0])) == "indefinite"
    assert m.eigen_signs(np.diag([1.0, 0.0])) == "semidefinite"


def test_classify():
    z = np.zeros(2)
    assert m.classify_critical_point(lambda p: p[0] ** 2 + p[1] ** 2, z) == "minimum"
    assert m.classify_critical_point(lambda p: -p[0] ** 2 - p[1] ** 2, z) == "maximum"
    assert m.classify_critical_point(lambda p: p[0] ** 2 - p[1] ** 2, z) == "saddle"
    assert m.classify_critical_point(lambda p: p[0] ** 4 + p[1] ** 4, z) == "inconclusive"


def test_looks_convex():
    pts = np.random.default_rng(17).uniform(-2, 2, (20, 2))
    assert m.looks_convex(lambda p: np.exp(p[0]) + p[1] ** 2, pts)
    assert not m.looks_convex(lambda p: np.sin(p[0]) + p[1] ** 2, pts)


def test_newton_method():
    A = np.array([[3.0, 1.0], [1.0, 2.0]])
    b = np.array([1.0, -1.0])
    x, steps = m.newton_method(lambda x: A @ x - b, lambda x: A, np.array([5.0, 5.0]))
    np.testing.assert_allclose(x, np.linalg.solve(A, b))
    assert steps <= 2                                      # one step for a quadratic (+1 to confirm)


def test_logistic_hessian_and_newton():
    rng = np.random.default_rng(17)
    X = np.column_stack([np.ones(200), rng.normal(size=(200, 2))])
    y = (X @ [0.5, 2.0, -1.0] + rng.logistic(size=200) > 0).astype(float)
    w0 = np.zeros(3)
    loss = lambda w: np.mean(np.log1p(np.exp(X @ w)) - y * (X @ w))
    np.testing.assert_allclose(m.logistic_loss_hessian(w0, X), m.numerical_hessian(loss, w0), atol=1e-5)
    assert m.eigen_signs(m.logistic_loss_hessian(w0, X)) == "positive definite"
    grad = lambda w: X.T @ (1 / (1 + np.exp(-(X @ w))) - y) / len(y)
    w, steps = m.newton_method(grad, lambda w: m.logistic_loss_hessian(w, X), w0)
    assert steps < 15
    np.testing.assert_allclose(grad(w), 0, atol=1e-9)
    E.check("logistic_newton_w", w)
