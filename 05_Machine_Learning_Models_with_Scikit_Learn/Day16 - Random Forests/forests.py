"""Day 16: Random forests, out of bag scores and variance reduction.

Fill in every TODO, then run: python -m pytest -v
"""
import sys
from pathlib import Path

import numpy as np
from sklearn.ensemble import ExtraTreesClassifier, RandomForestClassifier
from sklearn.metrics import roc_auc_score
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))  # find mldata.py when run directly
from mldata import churn_xy  # noqa: E402


def _auc(model, X, y):
    return float(roc_auc_score(y, model.predict_proba(X)[:, 1]))


def random_forest(n_estimators=300, max_features="sqrt", seed=0):
    """Unfitted RandomForestClassifier(n_estimators, max_features, min_samples_leaf=3, oob_score=True,
    random_state=seed)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def oob_vs_test(X_train, X_test, y_train, y_test):
    """(oob_score_, test accuracy) of random_forest() fitted on the training data."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def trees_curve(X_train, X_test, y_train, y_test, ns):
    """List of test ROC AUC of random_forest(n) for each n in ns. Switch the OOB score off here
    (set_params(oob_score=False)): with very few trees it is unreliable and warns."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def seed_spread(make_model, X_train, X_test, y_train, y_test, seeds):
    """Standard deviation (float) of the test ROC AUC of make_model(seed) over the seeds."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def extra_trees_auc(X_train, X_test, y_train, y_test):
    """Test ROC AUC of ExtraTreesClassifier(n_estimators=300, min_samples_leaf=3, random_state=0)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


if __name__ == "__main__":
    X, y = churn_xy()
    parts = train_test_split(X, y, test_size=0.25, stratify=y, random_state=0)
    print("OOB vs test accuracy:", tuple(round(v, 3) for v in oob_vs_test(*parts)))
    print("AUC by number of trees:", dict(zip([1, 10, 50, 300], np.round(trees_curve(*parts, [1, 10, 50, 300]), 3).tolist())))
    seeds = range(5)
    tree = seed_spread(lambda s: DecisionTreeClassifier(max_depth=6, random_state=s, max_features=0.5), *parts, seeds)
    forest = seed_spread(lambda s: random_forest(100, seed=s), *parts, seeds)
    print(f"spread of test AUC over seeds: tree {tree:.4f}, forest {forest:.4f}")
    print("extra trees AUC:", round(extra_trees_auc(*parts), 3))
