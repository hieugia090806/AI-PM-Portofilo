"""Day 20: Customer segmentation with k means, the elbow and silhouette methods, and cluster personas.

Fill in every TODO, then run: python -m pytest -v
"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
from sklearn.preprocessing import StandardScaler

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))  # find mldata.py when run directly
from mldata import load  # noqa: E402

SEGMENT_FEATURES = ["monthly_spend_k", "orders_last_90d", "days_since_last_order", "tenure_months", "app_sessions_30d"]


def segment_matrix(df):
    """StandardScaler().fit_transform of df[SEGMENT_FEATURES] (a NumPy array)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def fit_kmeans(X, k):
    """KMeans(n_clusters=k, n_init=10, random_state=0) fitted on X."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def inertia_curve(X, ks):
    """List of inertia_ for each k."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def silhouette_curve(X, ks):
    """List of silhouette_score(X, labels) for each k."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def cluster_profiles(df, labels):
    """DataFrame indexed by cluster: the mean of each SEGMENT_FEATURES column plus a "size" column."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def churn_by_cluster(df, labels):
    """Series: churn rate per cluster, highest first."""
    # TODO
    raise NotImplementedError("TODO: implement this")


if __name__ == "__main__":
    df = load("customers_churn")
    X = segment_matrix(df)
    ks = list(range(2, 9))
    for k, i, s in zip(ks, inertia_curve(X, ks), silhouette_curve(X, ks)):
        print(f"k={k}: inertia {i:8.0f}  silhouette {s:.3f}")
    labels = fit_kmeans(X, 4).labels_
    with pd.option_context("display.width", 140, "display.max_columns", 10):
        print(cluster_profiles(df, labels).round(1))
    print("churn rate by cluster:\n", churn_by_cluster(df, labels).round(3))
