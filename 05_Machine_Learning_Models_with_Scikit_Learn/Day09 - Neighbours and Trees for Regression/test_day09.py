"""Tests for Day 09. Run: python -m pytest -v"""
import pytest
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsRegressor
from sklearn.pipeline import Pipeline

import neighbors_trees as m
from checker import Expected
from mldata import houses_clean

E = Expected(__file__)
TRAIN, TEST = train_test_split(houses_clean(), test_size=0.2, random_state=0)


def test_knn_model():
    assert isinstance(m.knn_model(5, scale=False), KNeighborsRegressor)
    p = m.knn_model(5, scale=True)
    assert isinstance(p, Pipeline) and p[-1].n_neighbors == 5


def test_scaling_matters():
    raw, scaled = m.scaling_effect(TRAIN, TEST)
    assert scaled > raw
    E.check("knn", [round(raw, 6), round(scaled, 6)])


def test_tree_model():
    t = m.tree_model(3, 5)
    assert t.max_depth == 3 and t.min_samples_leaf == 5 and t.random_state == 0


def test_depth_overfitting():
    tr, te = m.depth_scores(TRAIN, TEST, [2, 6, None])
    assert tr[0] < tr[1] < tr[2]
    assert tr[2] > 0.99                                    # a full tree memorises the training set
    assert te[2] < tr[2] - 0.05
    E.check("tree", [[round(v, 6) for v in tr[:2]], [round(v, 6) for v in te[:2]]])   # full tree: ties may differ by version


def test_tree_rules():
    X, y = m.xy(TRAIN)
    text = m.tree_rules(m.tree_model(2).fit(X, y), m.FEATURES)
    assert text.splitlines()[0].startswith("|--- area_m2")
    assert text.count("value:") == 4
