"""Tests for Day 06. Run: python -m pytest -v"""
import inspect

import numpy as np
import pytest

import linear_algebra as m
from checker import Expected

E = Expected(__file__)


@pytest.fixture
def deliveries():
    rng = np.random.default_rng(6)
    distance = rng.uniform(1, 20, 200)
    items = rng.integers(1, 6, 200)
    minutes = 12 + 2.5 * distance + 3 * items + rng.normal(0, 4, 200)
    return np.column_stack([distance, items]), minutes


def test_add_bias():
    out = m.add_bias(np.array([[2.0, 3.0], [4.0, 5.0]]))
    assert out.tolist() == [[1, 2, 3], [1, 4, 5]]


def test_fit_recovers_true_weights(deliveries):
    X, y = deliveries
    w = m.fit_linear_regression(X, y)
    assert w.shape == (3,)
    np.testing.assert_allclose(w, [12, 2.5, 3], atol=1.5)
    E.check("weights", w)


def test_no_matrix_inverse():
    assert "inv(" not in inspect.getsource(m.fit_linear_regression)


def test_predict_and_metrics(deliveries):
    X, y = deliveries
    pred = m.predict(X, m.fit_linear_regression(X, y))
    E.check("predictions_first_5", pred[:5])
    E.check("mse", m.mse(y, pred))
    r2 = m.r2_score(y, pred)
    assert 0.9 < r2 <= 1
    E.check("r2", r2)
    assert m.r2_score(y, np.full_like(y, y.mean())) == pytest.approx(0)


def test_solve_bundle_prices():
    bundles = np.array([[1, 1, 0], [2, 0, 1], [0, 3, 1]], dtype=float)
    true_prices = np.array([290_000, 450_000, 150_000])
    prices = m.solve_bundle_prices(bundles, bundles @ true_prices)
    np.testing.assert_allclose(prices, true_prices)


def test_cosine_similarity():
    M = np.array([[1, 0, 1], [2, 0, 2], [0, 1, 0], [1, 1, 1]], dtype=float)
    S = m.cosine_similarity_matrix(M)
    np.testing.assert_allclose(np.diag(S), 1)
    np.testing.assert_allclose(S, S.T)
    assert S[0, 1] == pytest.approx(1)
    assert S[0, 2] == pytest.approx(0)
    E.check("cosine_matrix", S)


def test_most_similar():
    M = np.array([[1, 0, 1], [2, 0, 2], [0, 1, 0], [1, 1, 1]], dtype=float)
    assert m.most_similar(M, 0) == 1
    assert m.most_similar(M, 2) == 3
