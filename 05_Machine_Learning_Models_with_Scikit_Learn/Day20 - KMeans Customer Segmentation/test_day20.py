"""Tests for Day 20. Run: python -m pytest -v"""
import numpy as np
import pytest

import segmentation as m
from mldata import load

DF = load("customers_churn")


@pytest.fixture(scope="module")
def X():
    return m.segment_matrix(DF)


def test_matrix(X):
    assert X.shape == (3000, 5)
    np.testing.assert_allclose(X.mean(axis=0), 0, atol=1e-10)


def test_kmeans(X):
    km = m.fit_kmeans(X, 4)
    assert km.n_clusters == 4 and len(set(km.labels_)) == 4


def test_inertia_falls(X):
    curve = m.inertia_curve(X, [1, 2, 4, 8])
    assert all(a > b for a, b in zip(curve, curve[1:]))
    assert curve[0] == pytest.approx(3000 * 5)              # one cluster: total variance of scaled data


def test_silhouette(X):
    s = m.silhouette_curve(X, [2, 4, 8])
    assert all(0 < v < 1 for v in s)


def test_profiles_and_churn(X):
    labels = m.fit_kmeans(X, 4).labels_
    prof = m.cluster_profiles(DF, labels)
    assert prof.shape == (4, 6) and prof["size"].sum() == 3000
    churn = m.churn_by_cluster(DF, labels)
    assert churn.is_monotonic_decreasing
    worst = churn.index[0]
    assert prof.loc[worst, "days_since_last_order"] > DF["days_since_last_order"].mean()   # inactive customers leave
    assert churn.iloc[0] > 2 * churn.iloc[-1]
