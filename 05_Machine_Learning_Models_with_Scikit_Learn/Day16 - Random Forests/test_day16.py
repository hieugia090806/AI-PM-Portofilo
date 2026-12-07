"""Tests for Day 16. Run: python -m pytest -v"""
import pytest
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

import forests as m
from mldata import churn_xy

X, Y = churn_xy()
PARTS = train_test_split(X, Y, test_size=0.25, stratify=Y, random_state=0)


def test_random_forest_settings():
    rf = m.random_forest(50, 0.5, seed=3)
    assert rf.n_estimators == 50 and rf.max_features == 0.5
    assert rf.oob_score and rf.random_state == 3 and rf.min_samples_leaf == 3


def test_oob_close_to_test():
    oob, test = m.oob_vs_test(*PARTS)
    assert 0.7 < oob < 0.9
    assert abs(oob - test) < 0.04


def test_trees_curve():
    aucs = m.trees_curve(*PARTS, [1, 30, 200])
    assert aucs[1] > aucs[0] + 0.05
    assert aucs[2] >= aucs[1] - 0.01
    assert aucs[2] > 0.78


def test_forest_has_less_variance():
    seeds = range(4)
    tree = m.seed_spread(lambda s: DecisionTreeClassifier(max_depth=6, max_features=0.5, random_state=s), *PARTS, seeds)
    forest = m.seed_spread(lambda s: m.random_forest(60, seed=s), *PARTS, seeds)
    assert forest < tree                               # averaging many trees reduces variance


def test_extra_trees():
    assert 0.75 < m.extra_trees_auc(*PARTS) < 0.9
