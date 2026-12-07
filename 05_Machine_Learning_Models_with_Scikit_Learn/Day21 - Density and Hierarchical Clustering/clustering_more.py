"""Day 21: DBSCAN, agglomerative clustering and Gaussian mixtures compared on shapes with known answers.

Fill in every TODO, then run: python -m pytest -v
"""
import numpy as np
from sklearn.cluster import DBSCAN, AgglomerativeClustering, KMeans
from sklearn.datasets import make_blobs, make_moons
from sklearn.metrics import adjusted_rand_score
from sklearn.mixture import GaussianMixture
from sklearn.preprocessing import StandardScaler


def count_clusters(labels):
    """(number of clusters ignoring the noise label -1, number of noise points)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def dbscan_labels(X, eps=0.3, min_samples=5):
    """Labels of DBSCAN(eps, min_samples) on StandardScaler().fit_transform(X)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def agglomerative_labels(X, k=2, linkage="ward"):
    """Labels of AgglomerativeClustering(n_clusters=k, linkage=linkage) on scaled X."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def compare_on_moons(X, y):
    """{"kmeans": ARI, "dbscan": ARI, "single": ARI, "ward": ARI} with k = 2 where needed
    (KMeans(2, n_init=10, random_state=0) on scaled X; dbscan_labels(X, 0.3, 5))."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def gmm_bic(X, ks):
    """List of GaussianMixture(n_components=k, random_state=0).fit(X).bic(X) for each k."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def best_k_by_bic(X, ks):
    """The k with the LOWEST BIC (int)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def soft_membership(X, k):
    """predict_proba of GaussianMixture(n_components=k, random_state=0) fitted on X."""
    # TODO
    raise NotImplementedError("TODO: implement this")


if __name__ == "__main__":
    X, y = make_moons(400, noise=0.06, random_state=21)
    print("adjusted Rand index on moons:", {k: round(v, 3) for k, v in compare_on_moons(X, y).items()})
    print("DBSCAN clusters and noise:", count_clusters(dbscan_labels(X)))
    B, _ = make_blobs(600, centers=4, cluster_std=1.0, random_state=21)
    print("BIC for k = 1..7:", [round(b) for b in gmm_bic(B, range(1, 8))], "-> best k", best_k_by_bic(B, list(range(1, 8))))
