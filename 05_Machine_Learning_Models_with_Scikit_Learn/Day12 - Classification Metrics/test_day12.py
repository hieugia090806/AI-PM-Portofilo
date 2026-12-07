"""Tests for Day 12. Run: python -m pytest -v"""
import numpy as np
import pytest

import clf_metrics as m
from checker import Expected

E = Expected(__file__)
Y_SMALL = np.array([1, 1, 1, 0, 0, 0, 0, 0])
P_SMALL = np.array([1, 0, 1, 1, 0, 0, 0, 0])


@pytest.fixture(scope="module")
def ys():
    return m.churn_scores()


def test_confusion_counts():
    assert m.confusion_counts(Y_SMALL, P_SMALL) == {"tn": 4, "fp": 1, "fn": 1, "tp": 2}


def test_by_hand():
    p, r, f = m.precision_recall_f1({"tn": 4, "fp": 1, "fn": 1, "tp": 2})
    assert (p, r) == pytest.approx((2 / 3, 2 / 3))
    assert f == pytest.approx(2 / 3)
    assert m.precision_recall_f1({"tn": 5, "fp": 0, "fn": 3, "tp": 0}) == (0.0, 0.0, 0.0)


def test_metrics_at(ys):
    y, s = ys
    out = m.metrics_at(y, s, 0.5)
    c = m.confusion_counts(y, (s >= 0.5).astype(int))
    assert out["precision"] == pytest.approx(m.precision_recall_f1(c)[0])
    assert m.metrics_at(y, s, 1.1)["recall"] == 0
    E.check("at_half", {k: round(v, 6) for k, v in out.items()})


def test_threshold_for_recall(ys):
    y, s = ys
    t = m.threshold_for_recall(y, s, 0.7)
    assert m.metrics_at(y, s, t)["recall"] >= 0.7
    assert m.metrics_at(y, s, t + 1e-6)["recall"] < 0.7 or t >= s.max()
    E.check("t70", round(t, 6))


def test_ranking(ys):
    auc, ap = m.ranking_scores(*ys)
    assert 0.7 < auc < 0.9
    assert ap > ys[0].mean()                                # better than random
    E.check("ranking", [round(auc, 6), round(ap, 6)])


def test_cheapest(ys):
    y, s = ys
    grid = np.linspace(0.05, 0.95, 19)
    t, cost = m.cheapest_threshold(y, s, 100, 500, grid)
    assert t < 0.5                                          # missing a churner costs more, so flag more
    assert cost <= 500 * y.sum()                            # better than flagging nobody
    E.check("cheapest", [round(t, 6), cost])
