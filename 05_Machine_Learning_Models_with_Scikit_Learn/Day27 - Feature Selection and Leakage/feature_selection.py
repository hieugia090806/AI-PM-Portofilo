"""Day 27: Filter, wrapper and embedded feature selection, and detecting leaking features.

Fill in every TODO, then run: python -m pytest -v
"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.feature_selection import RFE, SelectFromModel, SelectKBest, mutual_info_classif
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score
from sklearn.preprocessing import StandardScaler

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))  # find mldata.py when run directly
from mldata import churn_xy, load  # noqa: E402


def add_noise(X, n=20, seed=27):
    """Copy of X with n extra columns noise_0 .. noise_{n-1} drawn from np.random.default_rng(seed).normal."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def kbest_names(X, y, k=6):
    """Columns kept by SelectKBest(score_func, k) with score_func = mutual_info_classif using random_state=0."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def rfe_names(X, y, n=6):
    """Columns kept by RFE(LogisticRegression(max_iter=2000), n_features_to_select=n) fitted on standardised X."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def forest_names(X, y, threshold="1.5*mean"):
    """Columns kept by SelectFromModel(RandomForestClassifier(200, min_samples_leaf=3, random_state=0),
    threshold=threshold)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def noise_kept(names):
    """How many of the names start with "noise_"."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def leakage_suspects(df, target, threshold=0.85):
    """Numeric columns (not the target) whose single feature max(AUC, 1 - AUC) against df[target] is >= threshold,
    sorted by that value (highest first)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


if __name__ == "__main__":
    X, y = churn_xy()
    Xn = add_noise(X)
    for name, names in [("mutual info", kbest_names(Xn, y)), ("RFE", rfe_names(Xn, y)),
                        ("forest median", forest_names(Xn, y, "median")), ("forest 1.5*mean", forest_names(Xn, y))]:
        print(f"{name:12} kept {len(names):2} features, {noise_kept(names)} of them noise")
    deliveries = load("deliveries").drop(columns=["order_id"])
    print("leakage suspects in deliveries:", leakage_suspects(deliveries, "late"))
