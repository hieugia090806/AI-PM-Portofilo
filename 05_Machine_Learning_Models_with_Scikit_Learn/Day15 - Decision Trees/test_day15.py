"""Tests for Day 15. Run: python -m pytest -v"""
import numpy as np
import pytest
from sklearn.metrics import roc_auc_score
from sklearn.model_selection import train_test_split

import trees as m
from checker import Expected
from mldata import churn_xy

E = Expected(__file__)
X, Y = churn_xy()
XTR, XTE, YTR, YTE = train_test_split(X, Y, test_size=0.25, stratify=Y, random_state=0)


def test_fit_tree():
    t = m.fit_tree(XTR, YTR, max_depth=3, min_samples_leaf=7)
    assert t.get_depth() == 3 and t.min_samples_leaf == 7 and t.random_state == 0


def test_depth_auc():
    tr, te = m.depth_auc(XTR, XTE, YTR, YTE, [2, 5, None])
    assert tr[0] < tr[1] < tr[2] and tr[2] == pytest.approx(1)
    assert te[1] > te[2]                                         # full depth overfits
    E.check("auc", [[round(v, 6) for v in tr[:2]], [round(v, 6) for v in te[:2]]])


def test_importances():
    top = m.top_importances(m.fit_tree(XTR, YTR, max_depth=4), 3)
    assert len(top) == 3 and top.is_monotonic_decreasing
    assert "days_since_last_order" in top.index
    E.check("top", list(top.index))


def test_pruning():
    alphas = m.pruning_alphas(XTR, YTR, every=40)
    assert alphas[0] == 0 and (np.diff(alphas) >= 0).all()
    best = m.best_ccp_alpha(XTR, YTR, alphas)
    assert best in alphas and best > 0
    pruned = m.fit_tree(XTR, YTR, ccp_alpha=best)
    full = m.fit_tree(XTR, YTR)
    assert pruned.get_n_leaves() < full.get_n_leaves() / 5
    auc = lambda t: roc_auc_score(YTE, t.predict_proba(XTE)[:, 1])
    assert auc(pruned) > auc(full) + 0.05
