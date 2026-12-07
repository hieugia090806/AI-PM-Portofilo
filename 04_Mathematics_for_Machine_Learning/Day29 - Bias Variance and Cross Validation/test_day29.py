"""Tests for Day 29. Run: python -m pytest -v"""
import numpy as np
import pytest

import bias_variance as m
from checker import Expected

E = Expected(__file__)


def test_fit_and_predict():
    x = np.linspace(-1, 1, 10)
    c = m.fit_poly(x, 2 - x + 3 * x ** 2, 2)
    np.testing.assert_allclose(c, [2, -1, 3], atol=1e-10)
    np.testing.assert_allclose(m.predict_poly(c, [0.0, 1.0]), [2, 4], atol=1e-10)
    c_ridge = m.fit_poly(x, 2 - x + 3 * x ** 2, 2, lam=1e6)
    assert np.abs(c_ridge[1:]).max() < 1e-3                           # slopes shrink, intercept stays


def test_kfold_indices():
    folds = m.kfold_indices(10, 3, seed=1)
    assert len(folds) == 3
    vals = np.concatenate([va for _, va in folds])
    assert sorted(vals.tolist()) == list(range(10))                  # every row validated once
    for tr, va in folds:
        assert len(set(tr) & set(va)) == 0 and len(tr) + len(va) == 10
    assert [len(va) for _, va in folds] == [4, 3, 3]


def test_cv_mse_shape_of_curve():
    x, y = m.make_data(60, np.random.default_rng(29))
    errs = {d: m.cv_mse(x, y, d) for d in (1, 5, 12)}
    assert errs[5] < errs[1]                                          # degree 1 underfits
    assert errs[5] < errs[12]                                         # degree 12 overfits
    E.check("cv_errors", [errs[1], errs[5], errs[12]])


def test_choose():
    x, y = m.make_data(60, np.random.default_rng(29))
    cands = [(d, lam) for d in (1, 3, 5, 9, 12) for lam in (0.0, 1e-3, 1e-1)]
    best = m.choose(x, y, cands)
    assert best in cands and best[0] >= 3
    E.check("best", list(best))


def test_bias_variance_tradeoff():
    b1, v1 = m.bias_variance(1, n_datasets=150)
    b5, v5 = m.bias_variance(5, n_datasets=150)
    b9, v9 = m.bias_variance(9, n_datasets=150)
    assert b1 > b5                                                    # simple model: high bias
    assert v9 > v5 > v1                                               # flexible model: high variance
    b9r, v9r = m.bias_variance(9, lam=1e-2, n_datasets=150)
    assert v9r < v9                                                   # ridge tames the variance
    E.check("bv_degree5", [b5, v5])
