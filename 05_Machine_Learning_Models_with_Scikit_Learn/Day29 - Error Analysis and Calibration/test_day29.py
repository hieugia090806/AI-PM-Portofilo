"""Tests for Day 29. Run: python -m pytest -v"""
import numpy as np
import pandas as pd
import pytest
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeClassifier

import error_analysis as m
from checker import Expected
from mldata import churn_xy

E = Expected(__file__)
PRED = m.price_predictions()
X, Y = churn_xy()


def test_error_by_segment():
    t = m.error_by_segment(PRED, "district")
    assert list(t.columns) == ["count", "mae", "mape"]
    assert t["count"].sum() == len(PRED) and t["mape"].is_monotonic_decreasing
    E.check("by_district", t.round(6))


def test_worst():
    w = m.worst_predictions(PRED, 4)
    assert len(w) == 4 and w["ape"].is_monotonic_decreasing
    assert w["ape"].iloc[0] == pytest.approx(((PRED["pred"] - PRED["price_billion"]).abs() / PRED["price_billion"]).max())


def test_calibration_table_and_brier():
    y = np.array([0, 0, 1, 1, 0, 1, 1, 1])
    p = np.array([0.1, 0.2, 0.8, 0.9, 0.15, 0.7, 0.85, 0.95])
    t = m.calibration_table(y, p, 2)
    assert list(t.columns) == ["mean_predicted", "fraction_positive"]
    assert t["fraction_positive"].tolist() == [0.0, 1.0]
    assert m.brier([0, 1], [0.0, 1.0]) == 0 and m.brier([0, 1], [0.5, 0.5]) == 0.25


def test_calibration_improves_brier():
    Xtr, Xte, ytr, yte = train_test_split(X, Y, test_size=0.3, stratify=Y, random_state=0)
    raw = RandomForestClassifier(200, random_state=0).fit(Xtr, ytr).predict_proba(Xte)[:, 1]
    cal = m.calibrated_forest(Xtr, ytr).predict_proba(Xte)[:, 1]
    assert m.brier(yte, cal) < m.brier(yte, raw)


def test_paired():
    lin = make_pipeline(StandardScaler(), LogisticRegression(max_iter=2000))
    res = m.paired_comparison(lin, DecisionTreeClassifier(max_depth=3, random_state=0), X, Y)
    assert res["n_folds"] == 10 and res["a_wins"] >= 9 and res["mean_diff"] > 0.02
