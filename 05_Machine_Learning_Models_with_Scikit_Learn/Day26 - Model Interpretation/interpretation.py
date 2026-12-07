"""Day 26: Explaining churn models: permutation importance, partial dependence and local explanations.

Fill in every TODO, then run: python -m pytest -v
"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.inspection import partial_dependence, permutation_importance
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))  # find mldata.py when run directly
from mldata import churn_xy  # noqa: E402


def permutation_top(model, X, y, k=5):
    """Series of the k largest importances_mean of permutation_importance(model, X, y, scoring="roc_auc",
    n_repeats=5, random_state=0), indexed by column name, largest first."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def importance_ranks(forest, X, y):
    """DataFrame indexed by feature with columns impurity_rank and permutation_rank (1 = most important),
    using forest.feature_importances_ and permutation_importance on (X, y) as above."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def pdp_curve(model, X, feature, grid_resolution=10):
    """(grid values, average predicted probability) from partial_dependence(model, X, [feature], ...)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def linear_contributions(pipe, x_row):
    """Series indexed by feature: coef_j * z_j where z = pipe[0].transform(x_row) (x_row is a one row DataFrame)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def top_reasons(pipe, x_row, k=3):
    """Names of the k features with the largest POSITIVE contribution (they raise the churn risk most)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


if __name__ == "__main__":
    X, y = churn_xy()
    Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.25, stratify=y, random_state=0)
    forest = RandomForestClassifier(200, min_samples_leaf=3, random_state=0).fit(Xtr, ytr)
    print("permutation importance:\n", permutation_top(forest, Xte, yte).round(4))
    grid, avg = pdp_curve(forest, Xte, "days_since_last_order")
    print("PDP days_since_last_order:", dict(zip(grid.round(0).tolist(), avg.round(3).tolist())))
    lin = make_pipeline(StandardScaler(), LogisticRegression(max_iter=2000)).fit(Xtr, ytr)
    customer = Xte.iloc[[0]]
    print(f"customer {customer.index[0]}: churn risk {lin.predict_proba(customer)[0, 1]:.2f}, "
          f"top reasons {top_reasons(lin, customer)}")
