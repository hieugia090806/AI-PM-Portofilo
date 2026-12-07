"""Tests for Day 08. Run: python -m pytest -v"""
import numpy as np
import pytest
from sklearn.model_selection import cross_val_score

import nonlinear_reg as m
from checker import Expected

E = Expected(__file__)
X, Y = m.tea_sales()


def test_models_fit_curves():
    lin = cross_val_score(m.poly_model(1), X, Y, cv=m.CV).mean()
    quad = cross_val_score(m.poly_model(2), X, Y, cv=m.CV).mean()
    spl = cross_val_score(m.spline_model(5), X, Y, cv=m.CV).mean()
    assert quad > lin + 0.2 and spl > lin + 0.2
    E.check("cv", [round(lin, 6), round(quad, 6), round(spl, 6)])


def test_degree_curve():
    tr, va = m.degree_curve(X, Y, [1, 2, 15])
    assert len(tr) == 3
    assert tr[2] >= tr[1] >= tr[0]                       # training score keeps growing
    assert va[1] > va[0]
    E.check("val", va[:2].round(6))                     # degree 15 is numerically fragile, not recorded


def test_best_degree():
    d = m.best_degree(X, Y, [1, 2, 3, 5, 10, 15])
    assert d in (2, 3, 5)


def test_learning_curve():
    n, tr, va = m.learning_curve_scores(m.poly_model(2), X, Y, [0.1, 0.5, 1.0])
    assert list(n) == [16, 80, 160]
    assert va[-1] > va[0]
    assert tr[-1] >= va[-1] - 0.05
