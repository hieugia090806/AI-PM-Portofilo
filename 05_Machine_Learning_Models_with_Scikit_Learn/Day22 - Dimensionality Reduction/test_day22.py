"""Tests for Day 22. Run: python -m pytest -v"""
import numpy as np
import pytest
from sklearn.datasets import load_digits
from sklearn.decomposition import PCA
from sklearn.model_selection import train_test_split

import dim_reduction as m
from checker import Expected

E = Expected(__file__)
X, Y = load_digits(return_X_y=True)


def test_numpy_matches_sklearn():
    ours = m.numpy_variance_ratio(X)
    assert ours.shape == (64,) and ours.sum() == pytest.approx(1)
    np.testing.assert_allclose(ours[:20], PCA().fit(X).explained_variance_ratio_[:20], atol=1e-10)


def test_components_for():
    k = m.components_for(X, 0.95)
    assert 20 < k < 40
    assert m.components_for(X, 0.8) < k
    E.check("k95", k)


def test_reconstruction():
    errs = [m.reconstruction_error(X, k) for k in (5, 20, 64)]
    assert errs[0] > errs[1] > errs[2]
    assert errs[2] == pytest.approx(0, abs=1e-20)


def test_classifier():
    parts = train_test_split(X, Y, test_size=0.25, stratify=Y, random_state=0)
    acc = m.accuracy_by_components(*parts, [2, 20, 40])
    assert acc[2] < 0.7 and acc[20] > 0.9
    assert m.pca_classifier(7)[1].n_components == 7
