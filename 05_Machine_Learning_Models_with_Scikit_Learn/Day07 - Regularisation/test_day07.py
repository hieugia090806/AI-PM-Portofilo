"""Tests for Day 07. Run: python -m pytest -v"""
import numpy as np
import pytest
from sklearn.linear_model import ElasticNet, Lasso, LinearRegression, Ridge

import regularization as m
from checker import Expected

E = Expected(__file__)


@pytest.fixture(scope="module")
def xy():
    return m.load_diabetes_xy()


def test_load(xy):
    X, Y = xy
    assert X.shape == (442, 10) and len(Y) == 442
    assert "bmi" in X.columns


def test_ridge_path_shrinks(xy):
    X, Y = xy
    path = m.ridge_path(X, Y, [0.01, 10, 1000, 100000])
    assert path.shape == (4, 10)
    norms = np.linalg.norm(path, axis=1)
    assert all(a > b for a, b in zip(norms, norms[1:]))
    assert (path[-1] != 0).all()                                  # ridge never hits exactly zero
    E.check("ridge_alpha10", path[1].round(6))


def test_lasso_zeroes_features(xy):
    X, Y = xy
    counts = m.lasso_nonzero(X, Y, [0.01, 1, 5, 20, 40])
    assert counts[0] == 10 and counts[-1] < counts[0]
    assert all(a >= b for a, b in zip(counts, counts[1:]))
    E.check("counts", counts)


def test_lasso_selected(xy):
    X, Y = xy
    kept = m.lasso_selected(X, Y, 10)
    assert "bmi" in kept and len(kept) < 10
    E.check("kept", kept)


def test_best_alpha_and_cv(xy):
    X, Y = xy
    a = m.best_ridge_alpha(X, Y, np.logspace(-3, 3, 25))
    assert 0.001 <= a <= 1000
    E.check("alpha", a)
    r2 = {n: m.cv_r2(mod, X, Y) for n, mod in
          [("ols", LinearRegression()), ("ridge", Ridge(1.0)), ("lasso", Lasso(1.0)), ("enet", ElasticNet(0.5, l1_ratio=0.5))]}
    assert all(0.4 < v < 0.55 for v in r2.values())
    E.check("cv_r2", {k: round(v, 6) for k, v in r2.items()})
