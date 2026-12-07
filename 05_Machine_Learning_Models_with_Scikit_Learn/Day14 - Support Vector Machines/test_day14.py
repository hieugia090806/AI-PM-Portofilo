"""Tests for Day 14. Run: python -m pytest -v"""
import numpy as np
import pytest
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import cross_val_score, train_test_split

import svm as m
from checker import Expected

E = Expected(__file__)


@pytest.fixture(scope="module")
def xy():
    return m.moons()


def test_moons(xy):
    X, y = xy
    assert X.shape == (400, 2) and y.mean() == 0.5


def test_rbf_beats_linear(xy):
    X, y = xy
    lin = cross_val_score(m.linear_svm(), X, y, cv=5).mean()
    rbf = cross_val_score(m.rbf_svm(), X, y, cv=5).mean()
    assert rbf > lin + 0.03
    assert m.rbf_svm(3, 0.5)[-1].gamma == 0.5
    E.check("acc", [round(lin, 6), round(rbf, 6)])


def test_grid(xy):
    X, y = xy
    grid = m.grid_accuracy(X, y, [0.1, 100], [0.1, 1, 50])
    assert grid.shape == (2, 3)
    assert grid.max() > 0.9
    assert grid[1, 2] < grid[1, 1]                       # huge C and gamma overfit
    E.check("grid", grid.round(6))


def test_support_vectors(xy):
    X, y = xy
    few = m.n_support_vectors(m.rbf_svm(100, 1).fit(X, y))
    many = m.n_support_vectors(m.rbf_svm(0.01, 1).fit(X, y))
    assert few < many


def test_scaling():
    data = load_breast_cancer()
    raw, scaled = m.scaling_effect(*train_test_split(data.data, data.target, random_state=0))
    assert scaled > raw + 0.02
