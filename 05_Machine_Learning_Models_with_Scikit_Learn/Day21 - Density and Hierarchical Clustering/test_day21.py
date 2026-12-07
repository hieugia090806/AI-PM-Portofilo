"""Tests for Day 21. Run: python -m pytest -v"""
import numpy as np
import pytest
from sklearn.datasets import make_blobs, make_moons

import clustering_more as m

MOONS = make_moons(400, noise=0.06, random_state=21)
BLOBS = make_blobs(600, centers=4, cluster_std=1.0, random_state=21)


def test_count_clusters():
    assert m.count_clusters([0, 0, 1, -1, 2, -1]) == (3, 2)
    assert m.count_clusters([-1, -1]) == (0, 2)


def test_dbscan_finds_two_moons():
    labels = m.dbscan_labels(MOONS[0], 0.3, 5)
    n, noise = m.count_clusters(labels)
    assert n == 2 and noise < 20


def test_agglomerative():
    labels = m.agglomerative_labels(BLOBS[0], 4, "ward")
    assert len(set(labels)) == 4


def test_compare_on_moons():
    ari = m.compare_on_moons(*MOONS)
    assert set(ari) == {"kmeans", "dbscan", "single", "ward"}
    assert ari["dbscan"] > 0.9 and ari["single"] > 0.9
    assert ari["kmeans"] < 0.6


def test_bic():
    ks = list(range(1, 8))
    bic = m.gmm_bic(BLOBS[0], ks)
    assert len(bic) == 7 and bic[3] < bic[0]
    assert m.best_k_by_bic(BLOBS[0], ks) == 4


def test_soft_membership():
    P = m.soft_membership(BLOBS[0], 4)
    assert P.shape == (600, 4)
    np.testing.assert_allclose(P.sum(axis=1), 1)
