"""Tests for Day 10. Run: python -m pytest -v"""
import inspect

import numpy as np
import pytest

import pca as m
from checker import Expected

E = Expected(__file__)


@pytest.fixture
def Z():
    return m.standardize(m.laptop_data())[0]


def test_standardize():
    X = m.laptop_data()
    Zs, mean, std = m.standardize(X)
    np.testing.assert_allclose(Zs.mean(axis=0), 0, atol=1e-12)
    np.testing.assert_allclose(Zs.std(axis=0), 1)
    np.testing.assert_allclose(Zs * std + mean, X)


def test_covariance(Z):
    np.testing.assert_allclose(m.covariance_matrix(Z), np.cov(Z, rowvar=False))
    assert "np.cov" not in inspect.getsource(m.covariance_matrix).split('"""')[-1]


def test_fit(Z):
    p = m.PCA(2).fit(Z)
    assert p.components_.shape == (2, 6)
    np.testing.assert_allclose(p.components_ @ p.components_.T, np.eye(2), atol=1e-10)
    assert p.explained_variance_[0] >= p.explained_variance_[1]
    assert p.explained_variance_ratio_.sum() > 0.9                  # two hidden factors
    for row in p.components_:
        assert row[np.argmax(np.abs(row))] > 0
    E.check("components", p.components_)
    E.check("ratio", p.explained_variance_ratio_)


def test_matches_svd(Z):
    p = m.PCA(3).fit(Z)
    _, s, Vt = np.linalg.svd(Z - Z.mean(axis=0), full_matrices=False)
    np.testing.assert_allclose(np.abs(p.components_), np.abs(Vt[:3]), atol=1e-8)
    np.testing.assert_allclose(p.explained_variance_, s[:3] ** 2 / (len(Z) - 1))


def test_transform_roundtrip(Z):
    p = m.PCA(6).fit(Z)
    np.testing.assert_allclose(p.inverse_transform(p.transform(Z)), Z, atol=1e-10)
    scores = m.PCA(2).fit(Z).transform(Z)
    assert scores.shape == (200, 2)
    np.testing.assert_allclose(np.corrcoef(scores.T)[0, 1], 0, atol=1e-10)   # uncorrelated scores


def test_components_for_and_error(Z):
    assert m.components_for(Z, 0.5) == 1
    k95 = m.components_for(Z, 0.95)
    E.check("k95", k95)
    errors = [m.reconstruction_error(Z, k) for k in range(1, 7)]
    assert all(a >= b - 1e-12 for a, b in zip(errors, errors[1:]))
    assert errors[-1] == pytest.approx(0, abs=1e-20)
    E.check("errors", errors[:5])
