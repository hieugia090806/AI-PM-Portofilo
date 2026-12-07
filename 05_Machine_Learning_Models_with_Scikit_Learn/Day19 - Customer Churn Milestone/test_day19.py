"""Tests for Day 19. Run: python -m pytest -v"""
import numpy as np
import pandas as pd
import pytest
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

import churn_classifier as m
from checker import Expected
from mldata import load

E = Expected(__file__)
DF = load("customers_churn")
TRAIN, TEST = train_test_split(DF, test_size=0.25, stratify=DF["churned"], random_state=42)


def test_pipeline():
    pipe = m.make_pipeline_for(LogisticRegression(max_iter=2000))
    assert list(pipe.named_steps) == ["prep", "model"]
    pipe.fit(TRAIN[m.FEATURES], TRAIN[m.TARGET])
    assert pipe.predict_proba(TEST[m.FEATURES]).shape == (len(TEST), 2)


def test_compare():
    table = m.compare(TRAIN, {"logreg": LogisticRegression(max_iter=2000),
                              "tree": DecisionTreeClassifier(max_depth=5, random_state=0)})
    assert list(table.columns) == ["auc_mean", "auc_std"]
    assert table.index[0] == "logreg"
    E.check("table", table.round(6))


def test_oof_and_threshold():
    pipe = m.make_pipeline_for(LogisticRegression(max_iter=2000))
    s = m.oof_scores(pipe, TRAIN)
    assert s.shape == (len(TRAIN),) and 0 <= s.min() and s.max() <= 1
    t = m.threshold_for_recall(TRAIN[m.TARGET], s, 0.7)
    assert 0.2 < t < 0.5
    assert ((s >= t) & (TRAIN[m.TARGET] == 1)).sum() / TRAIN[m.TARGET].sum() >= 0.7
    E.check("t", round(t, 6))


def test_test_report():
    pipe = m.make_pipeline_for(LogisticRegression(max_iter=2000))
    rep = m.test_report(pipe, TRAIN, TEST, 0.35)
    assert set(rep) == {"auc", "precision", "recall", "flagged"}
    assert 0.75 < rep["auc"] < 0.9 and isinstance(rep["flagged"], int)
    E.check("rep", {k: round(v, 6) for k, v in rep.items()})


def test_campaign_value():
    y = np.array([1, 1, 0, 0])
    assert m.campaign_value(y, [True, True, False, False], 100, 600, 0.5) == pytest.approx(2 * 300 - 200)
    assert m.campaign_value(y, [False] * 4) == 0
    assert m.campaign_value(y, [True] * 4, 100, 600, 0.4) == pytest.approx(0.4 * 600 * 2 - 400)


def test_report(tmp_path):
    table = pd.DataFrame({"auc_mean": [0.81, 0.77], "auc_std": [0.01, 0.02]}, index=["logreg", "tree"])
    res = {"table": table, "best": "logreg", "threshold": 0.3412, "n_test": 750, "value": 12345.6,
           "test": {"auc": 0.8123, "precision": 0.61, "recall": 0.72, "flagged": 260}}
    text = m.write_report(tmp_path / "r.md", res)
    assert (tmp_path / "r.md").read_text(encoding="utf-8") == text
    for line in ["# Churn Model Report", "- logreg: 0.810 ± 0.010", "- Model: logreg", "- Threshold: 0.341",
                 "## Test set (750 customers)", "- Recall: 72.0%", "- Customers flagged: 260",
                 "- Estimated campaign value: 12,346 thousand VND"]:
        assert line in text
