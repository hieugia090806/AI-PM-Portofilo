"""Tests for Day 06. Run: python -m pytest -v"""
import inspect

import numpy as np
import pytest

import least_squares as m
from checker import Expected

E = Expected(__file__)


def test_design_matrix():
    np.testing.assert_allclose(m.design_matrix(np.array([[2.0], [3.0]])), [[1, 2], [1, 3]])


def test_normal_equation():
    X, y = m.apartment_data()
    w = m.normal_equation(X, y)
    np.testing.assert_allclose(w, [0.6, 0.045, -0.08], atol=0.15)
    np.testing.assert_allclose(w, np.linalg.lstsq(m.design_matrix(X), y, rcond=None)[0])
    E.check("apartment_weights", w)


def test_polynomial_features():
    np.testing.assert_allclose(m.polynomial_features([2, 3], 3), [[1, 2, 4, 8], [1, 3, 9, 27]])


def test_fit_and_predict_polynomial():
    x = np.linspace(-2, 2, 9)
    coefs = m.fit_polynomial(x, 1 - 2 * x + 0.5 * x ** 2, 2)
    np.testing.assert_allclose(coefs, [1, -2, 0.5], atol=1e-10)
    np.testing.assert_allclose(m.predict_polynomial(coefs, [0, 2]), [1, -1], atol=1e-10)


def test_rmse_falls_with_degree():
    hours, temp = m.temperature_data()
    errors = [m.rmse(temp, m.predict_polynomial(m.fit_polynomial(hours, temp, d), hours)) for d in (1, 3, 5)]
    assert errors[0] > errors[1] > errors[2]
    assert m.rmse([1, 2], np.array([1, 4])) == pytest.approx(np.sqrt(2))
    E.check("temperature_rmse", errors)


def test_projection_matrix():
    X, y = m.apartment_data(20)
    A = m.design_matrix(X)
    P = m.projection_matrix(A)
    np.testing.assert_allclose(P @ P, P, atol=1e-10)                 # projecting twice changes nothing
    np.testing.assert_allclose(P, P.T, atol=1e-10)
    np.testing.assert_allclose(A.T @ (y - P @ y), 0, atol=1e-8)       # residual is orthogonal
    assert "inv(" not in inspect.getsource(m.projection_matrix)
