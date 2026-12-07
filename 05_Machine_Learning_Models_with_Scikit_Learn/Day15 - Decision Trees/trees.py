"""Day 15: Decision tree classifiers for churn: depth, importances and cost complexity pruning.

Fill in every TODO, then run: python -m pytest -v
"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.metrics import roc_auc_score
from sklearn.model_selection import cross_val_score, train_test_split
from sklearn.tree import DecisionTreeClassifier

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))  # find mldata.py when run directly
from mldata import churn_xy  # noqa: E402


def fit_tree(X, y, max_depth=None, min_samples_leaf=1, ccp_alpha=0.0):
    """A fitted DecisionTreeClassifier with these settings and random_state=0."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def depth_auc(X_train, X_test, y_train, y_test, depths):
    """(train ROC AUC list, test ROC AUC list) for fit_tree(max_depth=d) for every d."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def top_importances(tree, k=5):
    """Series of the k largest feature_importances_, indexed by feature name, largest first."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def pruning_alphas(X, y, every=20):
    """Every `every`-th value of the ccp_alphas of the pruning path, leaving out the last alpha."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def best_ccp_alpha(X, y, alphas):
    """The alpha (float) with the highest mean 5 fold ROC AUC for DecisionTreeClassifier(ccp_alpha, random_state=0)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


if __name__ == "__main__":
    X, y = churn_xy()
    Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.25, stratify=y, random_state=0)
    depths = [1, 2, 4, 6, 10, None]
    for d, a, b in zip(depths, *depth_auc(Xtr, Xte, ytr, yte, depths)):
        print(f"depth {str(d):4}: train AUC {a:.3f}  test AUC {b:.3f}")
    print("top features:\n", top_importances(fit_tree(Xtr, ytr, max_depth=4)).round(3))
    alpha = best_ccp_alpha(Xtr, ytr, pruning_alphas(Xtr, ytr))
    pruned = fit_tree(Xtr, ytr, ccp_alpha=alpha)
    print(f"best ccp_alpha {alpha:.5f}: {pruned.get_n_leaves()} leaves, "
          f"test AUC {roc_auc_score(yte, pruned.predict_proba(Xte)[:, 1]):.3f}")
