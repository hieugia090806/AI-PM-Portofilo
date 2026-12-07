"""Day 23: Unsupervised anomaly detection on transactions, evaluated with the hidden fraud labels.

Fill in every TODO, then run: python -m pytest -v
"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.ensemble import IsolationForest
from sklearn.metrics import average_precision_score
from sklearn.neighbors import LocalOutlierFactor
from sklearn.preprocessing import StandardScaler

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))  # find mldata.py when run directly
from mldata import load  # noqa: E402


def features(df):
    """DataFrame with columns log_amount (= np.log(amount_vnd)), hour, distance_from_home_km, tx_last_24h,
    new_device, foreign_ip."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def robust_z(s):
    """|s - median| / (1.4826 * MAD) where MAD is the median absolute deviation (Series)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def isolation_scores(X):
    """-IsolationForest(n_estimators=300, random_state=0).fit(X).score_samples(X)"""
    # TODO
    raise NotImplementedError("TODO: implement this")


def lof_scores(X, n_neighbors=20):
    """-negative_outlier_factor_ of LocalOutlierFactor(n_neighbors) fitted on StandardScaler().fit_transform(X)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def precision_at_k(y, scores, k):
    """Fraction of real positives among the k highest scores."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def evaluate(y, scores, k=50):
    """(average precision, precision at k)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def flag(X, contamination=0.02):
    """Boolean array: True where IsolationForest(n_estimators=300, contamination=..., random_state=0)
    .fit_predict(X) == -1."""
    # TODO
    raise NotImplementedError("TODO: implement this")


if __name__ == "__main__":
    df = load("transactions")
    X, y = features(df), df["is_fraud"]
    print(f"fraud rate {y.mean():.2%}; scores as (average precision, precision@50):")
    print("  robust z on amount:", evaluate(y, robust_z(X["log_amount"])))
    print("  isolation forest:  ", evaluate(y, isolation_scores(X)))
    print("  local outlier f.:  ", evaluate(y, lof_scores(X)))
    flags = flag(X, 0.02)
    print(f"flagged {flags.sum()} transactions, {y[flags].mean():.0%} of them are fraud")
