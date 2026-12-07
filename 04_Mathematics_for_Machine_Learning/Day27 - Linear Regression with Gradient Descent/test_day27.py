"""Tests for Day 27. Run: python -m pytest -v"""
import numpy as np
import pytest

import linreg_gd as m
from checker import Expected

E = Expected(__file__)


@pytest.fixture
def data():
    X, y = m.ride_data()
    Xtr, Xte, ytr, yte = m.train_test_split(X, y, 0.2, seed=1)
    mean, std = m.fit_standardizer(Xtr)
    return m.apply_standardizer(Xtr, mean, std), m.apply_standardizer(Xte, mean, std), ytr, yte


def normal_eq(X, y):
    Xb = m.add_bias(X)
    return np.linalg.solve(Xb.T @ Xb, Xb.T @ y)


def test_split():
    X, y = np.arange(20).reshape(10, 2), np.arange(10)
    Xtr, Xte, ytr, yte = m.train_test_split(X, y, 0.3, seed=0)
    assert len(Xte) == 3 and len(Xtr) == 7
    assert sorted(np.concatenate([ytr, yte]).tolist()) == list(range(10))
    np.testing.assert_array_equal(Xte[:, 0] // 2, yte)                  # rows stay aligned


def test_standardizer():
    X = np.array([[1.0, 10.0], [3.0, 30.0]])
    mean, std = m.fit_standardizer(X)
    np.testing.assert_allclose(m.apply_standardizer(X, mean, std), [[-1, -1], [1, 1]])


def test_batch_gd_matches_normal_equation(data):
    Ztr, _, ytr, _ = data
    w, losses = m.batch_gd(Ztr, ytr, lr=0.1, epochs=2000)
    np.testing.assert_allclose(w, normal_eq(Ztr, ytr), atol=1e-6)
    assert losses[0] == pytest.approx(np.mean(ytr ** 2))
    assert (np.diff(losses) <= 1e-9).all()                                # loss never goes up
    E.check("losses_first_3", losses[:3])


def test_minibatch_sgd(data):
    Ztr, Zte, ytr, yte = data
    w, losses = m.minibatch_sgd(Ztr, ytr, lr=0.01, epochs=40, batch_size=16, seed=2)
    assert len(losses) == 40
    assert losses[-1] < losses[0]
    best = np.mean((m.add_bias(Zte) @ normal_eq(Ztr, ytr) - yte) ** 2)
    assert np.mean((m.add_bias(Zte) @ w - yte) ** 2) < best * 1.3                       # close to the exact optimum
    E.check("sgd_w", w)


def test_ridge(data):
    Ztr, _, ytr, _ = data
    np.testing.assert_allclose(m.ridge_closed_form(Ztr, ytr, 0), normal_eq(Ztr, ytr))
    w_big = m.ridge_closed_form(Ztr, ytr, 1e6)
    assert np.abs(w_big[1:]).max() < 0.1                                  # slopes shrink to 0
    assert w_big[0] == pytest.approx(ytr.mean())                          # intercept is not penalised
    E.check("ridge_10", m.ridge_closed_form(Ztr, ytr, 10))
