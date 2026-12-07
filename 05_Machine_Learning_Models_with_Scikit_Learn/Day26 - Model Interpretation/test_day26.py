"""Tests for Day 26. Run: python -m pytest -v"""
import numpy as np
import pytest
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

import interpretation as m
from checker import Expected
from mldata import churn_xy

E = Expected(__file__)
X, Y = churn_xy()
XTR, XTE, YTR, YTE = train_test_split(X, Y, test_size=0.25, stratify=Y, random_state=0)


@pytest.fixture(scope="module")
def forest():
    return RandomForestClassifier(100, min_samples_leaf=3, random_state=0).fit(XTR, YTR)


@pytest.fixture(scope="module")
def lin():
    return make_pipeline(StandardScaler(), LogisticRegression(max_iter=2000)).fit(XTR, YTR)


def test_permutation_top(forest):
    top = m.permutation_top(forest, XTE, YTE, 3)
    assert len(top) == 3 and top.is_monotonic_decreasing
    assert top.index[0] == "days_since_last_order"


def test_ranks(forest):
    ranks = m.importance_ranks(forest, XTE, YTE)
    assert list(ranks.columns) == ["impurity_rank", "permutation_rank"]
    assert sorted(ranks["impurity_rank"]) == list(range(1, len(X.columns) + 1))
    assert ranks.loc["days_since_last_order", "permutation_rank"] == 1


def test_pdp(forest):
    grid, avg = m.pdp_curve(forest, XTE, "days_since_last_order", 8)
    assert len(grid) == len(avg) == 8
    assert avg[-1] > avg[0] + 0.15                        # longer since last order -> more churn


def test_linear_contributions_add_up(lin):
    row = XTE.iloc[[5]]
    c = m.linear_contributions(lin, row)
    logit = lin.decision_function(row)[0]
    assert c.sum() + lin[-1].intercept_[0] == pytest.approx(logit)
    E.check("contrib", c.round(8))


def test_top_reasons(lin):
    row = XTE.iloc[[0]]
    reasons = m.top_reasons(lin, row, 3)
    c = m.linear_contributions(lin, row)
    assert len(reasons) <= 3 and all(c[r] > 0 for r in reasons)
    assert c[reasons[0]] == c.max()
