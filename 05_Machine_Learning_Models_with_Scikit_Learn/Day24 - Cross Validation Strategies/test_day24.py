"""Tests for Day 24. Run: python -m pytest -v"""
import numpy as np
import pytest
from sklearn.model_selection import KFold, StratifiedKFold

import cv_strategies as m
from checker import Expected
from mldata import houses_clean

E = Expected(__file__)


def test_fold_positive_rates():
    y = np.r_[np.ones(20), np.zeros(80)]
    plain = m.fold_positive_rates(y, KFold(5))
    strat = m.fold_positive_rates(y, StratifiedKFold(5))
    assert plain[0] == 1.0 and plain[-1] == 0.0                # unshuffled KFold: disaster
    assert strat == pytest.approx([0.2] * 5)


def test_random_vs_group():
    rnd, grp = m.random_vs_group(houses_clean())
    assert rnd > 0.85
    assert grp < rnd - 0.1                                     # unseen districts are much harder
    E.check("r2", [round(rnd, 6), round(grp, 6)])


def test_time_folds():
    folds = m.time_folds(100, 4)
    assert len(folds) == 4
    assert all(last < first for last, first in folds)          # always train on the past
    assert folds[0] == (19, 20) and folds[-1] == (79, 80)


def test_leakage():
    X, y = m.noise_data()
    leaky = m.leaky_selection_accuracy(X, y)
    honest = m.honest_selection_accuracy(X, y)
    assert leaky > 0.8
    assert honest < 0.65
    E.check("acc", [round(leaky, 6), round(honest, 6)])
