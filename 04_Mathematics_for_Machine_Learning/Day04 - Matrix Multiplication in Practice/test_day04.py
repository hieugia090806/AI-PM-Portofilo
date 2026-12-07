"""Tests for Day 04. Run: python -m pytest -v"""
import inspect

import numpy as np
import pytest

import matmul as m
from checker import Expected

E = Expected(__file__)


def test_matmul_loops():
    rng = np.random.default_rng(4)
    A, B = rng.normal(size=(3, 4)), rng.normal(size=(4, 2))
    np.testing.assert_allclose(m.matmul_loops(A, B), A @ B)
    with pytest.raises(ValueError):
        m.matmul_loops(np.ones((2, 3)), np.ones((2, 3)))
    src = inspect.getsource(m.matmul_loops).split('"""')[-1]
    assert "@" not in src and "np.dot" not in src and "matmul(" not in src


def test_multiplication_count():
    assert m.multiplication_count((2, 3), (3, 4)) == 24
    assert m.multiplication_count((784, 128), (128, 10)) == 784 * 128 * 10


def test_dense_layer():
    X = np.array([[1.0, 2.0], [0.0, -1.0], [3.0, 1.0]])
    W = np.array([[0.5, -1.0, 2.0], [1.0, 0.0, -0.5]])
    b = np.array([0.1, 0.2, 0.3])
    out = m.dense_layer(X, W, b)
    assert out.shape == (3, 3)
    E.check("dense", out)


def test_is_stochastic():
    assert m.is_stochastic(m.WEATHER)
    assert not m.is_stochastic([[0.5, 0.6], [0.5, 0.5]])
    assert not m.is_stochastic([[1.2, -0.2], [0.5, 0.5]])
    assert not m.is_stochastic([[0.5, 0.5]])


def test_steps():
    today = np.array([1.0, 0, 0])
    np.testing.assert_allclose(m.step(today, m.WEATHER), [0.6, 0.3, 0.1])
    week = m.after_n_steps(today, m.WEATHER, 7)
    assert week.sum() == pytest.approx(1)
    E.check("after_7_days", week)


def test_stationary():
    pi = m.stationary_distribution(m.WEATHER)
    np.testing.assert_allclose(pi @ m.WEATHER, pi, atol=1e-12)
    assert pi.sum() == pytest.approx(1)
    np.testing.assert_allclose(m.after_n_steps([0, 0, 1.0], m.WEATHER, 100), pi, atol=1e-9)
    E.check("stationary", pi)
