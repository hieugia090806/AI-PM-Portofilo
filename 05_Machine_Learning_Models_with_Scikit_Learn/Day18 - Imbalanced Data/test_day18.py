"""Tests for Day 18. Run: python -m pytest -v"""
import numpy as np
import pandas as pd
import pytest
from sklearn.model_selection import train_test_split

import imbalance as m
from checker import Expected

E = Expected(__file__)


@pytest.fixture(scope="module")
def parts():
    X, y = m.fraud_xy()
    return train_test_split(X, y, test_size=0.3, stratify=y, random_state=0)


def test_fraud_xy():
    X, y = m.fraud_xy()
    assert X.shape == (6000, 13) and y.sum() == 79
    assert "merchant_category_travel" in X.columns


def test_accuracy_trap(parts):
    acc, rec = m.accuracy_trap(*parts)
    assert acc > 0.98 and rec == 0


def test_class_weights(parts):
    out = m.weighted_vs_plain(*parts)
    assert out["balanced"][1] > out["plain"][1] + 0.2          # far more fraud caught
    assert out["balanced"][0] < out["plain"][0]                 # at the price of more false alarms
    E.check("pr", {k: [round(a, 6), round(b, 6)] for k, (a, b) in out.items()})


def test_oversample():
    X = pd.DataFrame({"a": range(10)})
    y = pd.Series([0] * 8 + [1] * 2)
    Xb, yb = m.random_oversample(X, y, seed=1)
    assert len(Xb) == 16 and yb.value_counts().tolist() == [8, 8]
    assert set(Xb.loc[yb == 1, "a"]) <= {8, 9}
    pd.testing.assert_index_equal(Xb.index, yb.index)


def test_precision_at_k():
    y = np.array([0, 1, 0, 1, 0])
    s = np.array([0.1, 0.9, 0.8, 0.7, 0.2])
    assert m.precision_at_k(y, s, 1) == 1.0
    assert m.precision_at_k(y, s, 3) == pytest.approx(2 / 3)


def test_best_f1(parts):
    Xtr, Xte, ytr, yte = parts
    s = m.logreg("balanced").fit(Xtr, ytr).predict_proba(Xte)[:, 1]
    t, f1 = m.best_f1_threshold(yte, s)
    assert 0 < t < 1 and 0.3 < f1 <= 1
    assert m.best_f1_threshold(np.array([0, 0, 1, 1]), np.array([0.1, 0.2, 0.8, 0.9])) == (0.8, 1.0)
    E.check("f1", [round(t, 6), round(f1, 6)])
