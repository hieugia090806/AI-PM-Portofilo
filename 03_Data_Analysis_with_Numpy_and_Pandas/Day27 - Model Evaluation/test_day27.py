"""Tests for Day 27. Run: python -m pytest -v (compare with SQL Day 29!)"""
import numpy as np
import pytest

import evaluation as m
from checker import Expected
from vinashop import load

E = Expected(__file__)


@pytest.fixture
def p():
    return load("churn_predictions")


def test_confusion_matrix(p):
    cm = m.confusion_matrix(p["actual_churn"], p["predicted_churn"])
    assert cm.shape == (2, 2) and cm.values.sum() == 60
    assert cm.index.name == "actual" and cm.columns.name == "predicted"
    E.check("confusion_matrix", cm)
    assert m.confusion_matrix([0, 0], [0, 0]).values.tolist() == [[2, 0], [0, 0]]


def test_metrics(p):
    out = m.metrics(p["actual_churn"], p["predicted_churn"])
    assert out == {"accuracy": 0.85, "precision": 0.846, "recall": 0.815, "f1": 0.83}
    assert m.metrics([0, 0], [0, 0])["precision"] == 0.0


def test_threshold_table(p):
    t = m.threshold_table(p["actual_churn"], p["churn_score"], [0.3, 0.4, 0.5, 0.6, 0.7])
    assert list(t.columns) == ["precision", "recall", "f1"] and t.index.name == "threshold"
    E.check("threshold_table", t)


def test_best_threshold(p):
    E.check("best_threshold", m.best_threshold(p["actual_churn"], p["churn_score"], np.round(np.arange(0.2, 0.85, 0.05), 2)))


def test_roc_and_auc(p):
    roc = m.roc_points(p["actual_churn"], p["churn_score"])
    assert roc.iloc[0].tolist() == [0.0, 0.0] and roc.iloc[-1].tolist() == [1.0, 1.0]
    assert roc["fpr"].is_monotonic_increasing and roc["tpr"].is_monotonic_increasing
    a = m.auc(roc)
    assert 0.5 < a <= 1
    E.check("auc", a)
    perfect = m.roc_points([0, 0, 1, 1], [0.1, 0.2, 0.8, 0.9])
    assert m.auc(perfect) == 1.0


def test_calibration(p):
    c = m.calibration_table(p["actual_churn"], p["churn_score"])
    assert c["customers"].sum() == 60
    E.check("calibration", c)
