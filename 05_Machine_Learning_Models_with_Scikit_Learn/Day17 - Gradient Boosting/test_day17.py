"""Tests for Day 17. Run: python -m pytest -v"""
import pytest
from sklearn.ensemble import HistGradientBoostingClassifier, RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

import boosting as m
from checker import Expected
from mldata import churn_xy, load

E = Expected(__file__)
X, Y = churn_xy()
PARTS = train_test_split(X, Y, test_size=0.25, stratify=Y, random_state=0)


def test_staged_and_best():
    aucs = m.staged_auc(*PARTS, n_estimators=150)
    assert len(aucs) == 150
    n, best = m.best_stage(aucs)
    assert best == max(aucs) and aucs[n - 1] == best
    assert best > aucs[0] + 0.03
    assert m.best_stage([0.5, 0.7, 0.6]) == (2, 0.7)
    assert 0.78 < best < 0.85                            # exact value varies slightly between sklearn versions


def test_early_stopping():
    model, n = m.hgb_early_stopping(PARTS[0], PARTS[2])
    assert isinstance(model, HistGradientBoostingClassifier)
    assert 5 < n < 1000                                   # stopped long before max_iter


def test_learning_rates():
    table = m.learning_rate_table(*PARTS, [1.0, 0.05], n_estimators=200)
    (n_fast, auc_fast), (n_slow, auc_slow) = table[1.0], table[0.05]
    assert n_fast < n_slow                                # a big learning rate peaks early
    assert auc_slow >= auc_fast - 0.005


def test_native_categories():
    raw = load("customers_churn")
    tr, te = train_test_split(raw, test_size=0.25, stratify=raw["churned"], random_state=0)
    auc = m.native_categorical_auc(tr, te)
    assert 0.75 < auc < 0.9


def test_compare_cv():
    scores = m.compare_cv({"logreg": make_pipeline(StandardScaler(), LogisticRegression(max_iter=2000)),
                           "hgb": HistGradientBoostingClassifier(max_iter=100, learning_rate=0.05, random_state=0)},
                          X, Y)
    assert set(scores) == {"logreg", "hgb"}
    assert all(0.75 < v < 0.9 for v in scores.values())
