"""Tests for Day 27. Run: python -m pytest -v"""
import numpy as np
import pandas as pd
import pytest

import feature_selection as m
from checker import Expected
from mldata import churn_xy, load

E = Expected(__file__)
X, Y = churn_xy()


@pytest.fixture(scope="module")
def Xn():
    return m.add_noise(X)


def test_add_noise(Xn):
    assert Xn.shape == (3000, X.shape[1] + 20)
    assert list(Xn.columns[-2:]) == ["noise_18", "noise_19"]
    assert X.shape[1] == 21                                         # original untouched


def test_kbest(Xn):
    names = m.kbest_names(Xn, Y, 6)
    assert len(names) == 6 and "days_since_last_order" in names
    assert m.noise_kept(names) <= 1
    assert m.noise_kept(m.kbest_names(Xn, Y, 12)) >= 2           # ask for too many and noise sneaks in


def test_rfe(Xn):
    names = m.rfe_names(Xn, Y, 6)
    assert len(names) == 6 and m.noise_kept(names) == 0
    E.check("rfe", names)


def test_forest(Xn):
    names = m.forest_names(Xn, Y)
    assert "days_since_last_order" in names and m.noise_kept(names) == 0
    assert m.noise_kept(m.forest_names(Xn, Y, "median")) > 5     # impurity importance gives noise some credit


def test_noise_kept():
    assert m.noise_kept(["a", "noise_1", "noise_22"]) == 2


def test_leakage():
    df = load("deliveries").drop(columns=["order_id"])
    suspects = m.leakage_suspects(df, "late")
    assert suspects == ["actual_delivery_min"]
    assert m.leakage_suspects(pd.DataFrame({"a": [1, 2, 3, 4], "y": [1, 1, 0, 0]}), "y") == ["a"]   # 1 - AUC counts
