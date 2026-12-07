"""Tests for Day 06. Run: python -m pytest -v"""
import numpy as np
import pytest
from sklearn.model_selection import train_test_split

import linear_models as m
from checker import Expected
from mldata import houses_clean

E = Expected(__file__)


@pytest.fixture(scope="module")
def xy():
    return m.design(houses_clean())


def test_design(xy):
    X, Y = xy
    assert list(X.columns[:5]) == m.NUMERIC
    assert X.shape[1] == 5 + 11
    assert "district_Binh Tan" not in X.columns                  # first category dropped
    assert not X.isna().any().any()
    assert Y.iloc[0] == pytest.approx(np.log(houses_clean()["price_billion"].iloc[0]))


def test_fit_and_coefficients(xy):
    X, Y = xy
    model = m.fit_linear(X, Y)
    coef = m.coefficients(model, X.columns)
    assert coef.is_monotonic_decreasing
    assert coef.index[0] == "district_District 1"
    assert coef["building_age"] < 0 and coef["has_balcony"] > 0
    E.check("coef", coef.round(8))


def test_metrics():
    out = m.regression_metrics(np.array([1.0, 2.0, 3.0]), np.array([1.0, 2.0, 5.0]))
    assert out["mae"] == pytest.approx(2 / 3)
    assert out["rmse"] == pytest.approx(np.sqrt(4 / 3))
    assert out["r2"] == pytest.approx(1 - 4 / 2)


def test_test_set_quality(xy):
    X, Y = xy
    Xtr, Xte, ytr, yte = train_test_split(X, Y, test_size=0.2, random_state=0)
    out = m.regression_metrics(yte, m.fit_linear(Xtr, ytr).predict(Xte))
    assert out["r2"] > 0.85
    E.check("metrics", {k: round(v, 8) for k, v in out.items()})


def test_matches_lstsq(xy):
    X, Y = xy
    assert m.max_difference_from_lstsq(X, Y) < 1e-8


def test_percent_effect():
    assert m.percent_effect(0) == 0
    assert m.percent_effect(np.log(1.5)) == pytest.approx(50)
