"""Tests for Day 05. Run: python -m pytest -v"""
import numpy as np
import pandas as pd
import pytest
from sklearn.base import clone
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import cross_val_score
from sklearn.pipeline import make_pipeline

import custom_transformers as m
from checker import Expected
from mldata import houses_clean

E = Expected(__file__)
DF = houses_clean()


def test_ratio_features():
    X = pd.DataFrame({"area_m2": [60.0, 90.0], "bedrooms": [2, 3], "bathrooms": [1, 3]})
    out = m.RatioFeatures().fit_transform(X)
    assert out["area_per_bedroom"].tolist() == [30, 30]
    assert out["bath_per_bed"].tolist() == [0.5, 1.0]
    assert "area_per_bedroom" not in X.columns                      # input untouched


def test_quantile_clipper():
    X = pd.DataFrame({"a": np.arange(101.0), "b": np.arange(101.0) * 10})
    clip = m.QuantileClipper(0.1, 0.9).fit(X)
    assert clip.lower_["a"] == 10 and clip.upper_["b"] == 900
    out = clip.transform(pd.DataFrame({"a": [-5.0, 50, 500], "b": [0.0, 1000, 450]}))
    assert out["a"].tolist() == [10, 50, 90]
    assert out["b"].tolist() == [100, 900, 450]
    assert clone(clip).get_params() == {"lower": 0.1, "upper": 0.9}


def test_target_encoder_smoothing():
    X = pd.DataFrame({"district": ["A", "A", "A", "B"]})
    y = pd.Series([2.0, 4.0, 6.0, 10.0])
    enc = m.SmoothedTargetEncoder("district", m=1).fit(X, y)
    assert enc.global_mean_ == pytest.approx(5.5)
    assert enc.mapping_["A"] == pytest.approx((3 * 4 + 5.5) / 4)
    assert enc.mapping_["B"] == pytest.approx((10 + 5.5) / 2)
    out = enc.transform(pd.DataFrame({"district": ["B", "Z"]}))
    assert out["district"].tolist() == pytest.approx([7.75, 5.5])


def test_target_encoder_in_pipeline():
    X = DF[["district", "area_m2"]]
    pipe = make_pipeline(m.SmoothedTargetEncoder("district", m=20), LinearRegression())
    scores = cross_val_score(pipe, X, np.log(DF["price_billion"]), cv=5)
    assert scores.mean() > 0.6
    enc = m.SmoothedTargetEncoder("district", m=20).fit(DF[["district"]], DF["price_billion"])
    assert enc.mapping_["District 1"] > enc.mapping_["Binh Tan"]
    E.check("mapping", {k: round(v, 6) for k, v in sorted(enc.mapping_.items())})


def test_log_transformer():
    t = m.log_transformer()
    x = np.array([[0.0], [1.0], [9.0]])
    y = t.fit_transform(x)
    np.testing.assert_allclose(y, np.log1p(x))
    np.testing.assert_allclose(t.inverse_transform(y), x)
