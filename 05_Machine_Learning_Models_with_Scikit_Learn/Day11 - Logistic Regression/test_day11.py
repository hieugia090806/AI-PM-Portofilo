"""Tests for Day 11. Run: python -m pytest -v"""
import numpy as np
import pytest
from sklearn.model_selection import train_test_split

import logistic as m
from checker import Expected

E = Expected(__file__)


@pytest.fixture(scope="module")
def parts():
    X, y = m.load_cancer()
    return train_test_split(X, y, test_size=0.25, stratify=y, random_state=0)


def test_load():
    X, y = m.load_cancer()
    assert X.shape == (569, 30)
    assert y.sum() == 212                                     # 212 malignant tumours


def test_pipeline(parts):
    Xtr, Xte, ytr, yte = parts
    pipe = m.logistic_pipeline(0.5)
    assert pipe[-1].C == 0.5
    acc = pipe.fit(Xtr, ytr).score(Xte, yte)
    assert acc > 0.95
    E.check("proba_first5", pipe.predict_proba(Xte)[:5, 1].round(5))


def test_threshold():
    np.testing.assert_array_equal(m.predict_with_threshold([0.1, 0.5, 0.7], 0.5), [0, 1, 1])
    np.testing.assert_array_equal(m.predict_with_threshold([0.1, 0.5, 0.7], 0.6), [0, 0, 1])


def test_lower_threshold_misses_fewer(parts):
    Xtr, Xte, ytr, yte = parts
    proba = m.logistic_pipeline().fit(Xtr, ytr).predict_proba(Xte)[:, 1]
    missed = lambda t: int(((m.predict_with_threshold(proba, t) == 0) & (yte == 1)).sum())
    alarms = lambda t: int(((m.predict_with_threshold(proba, t) == 1) & (yte == 0)).sum())
    assert missed(0.2) <= missed(0.5) and alarms(0.2) >= alarms(0.5)


def test_coefficients(parts):
    Xtr, _, ytr, _ = parts
    pipe = m.logistic_pipeline().fit(Xtr, ytr)
    top = m.top_coefficients(pipe, 5)
    assert len(top) == 5 and top.abs().is_monotonic_decreasing
    odds = m.odds_ratios(pipe)
    assert odds[top.index[0]] == pytest.approx(np.exp(top.iloc[0]))
    E.check("top_names", list(top.index))


def test_c_sweep(parts):
    scores = m.c_sweep(*parts, [0.0001, 1.0])
    assert scores[1.0] > scores[0.0001]
    E.check("sweep", {k: round(v, 6) for k, v in scores.items()})
