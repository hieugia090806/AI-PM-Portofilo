"""Tests for Day 02. Run: python -m pytest -v"""
import numpy as np
import pandas as pd
import pytest

import eda_ml as m
from checker import Expected
from mldata import load

E = Expected(__file__)
DF = load("houses_hcm")


def test_missing_report():
    rep = m.missing_report(DF)
    assert list(rep.index) == ["building_age", "floor"]
    assert rep.iloc[0] >= rep.iloc[1]
    E.check("missing", rep.round(6))


def test_feature_types():
    num, cat = m.feature_types(DF)
    assert cat == ["district", "furnished", "legal_status"]
    assert "price_billion" not in num and "listing_id" not in num
    assert num[0] == "area_m2"


def test_target_summary():
    s = m.target_summary(DF["price_billion"])
    assert s["mean"] > s["median"] and s["skew"] > 1           # right skewed
    log_s = m.target_summary(np.log(DF["price_billion"]))
    assert abs(log_s["skew"]) < s["skew"]
    E.check("summary", {k: round(v, 6) for k, v in s.items()})


def test_correlations():
    c = m.correlations_with_target(DF)
    assert c.abs().is_monotonic_decreasing
    assert c.index[0] == "area_m2"
    assert c["distance_center_km"] < 0
    E.check("corr", c.round(6))


def test_iqr_outliers():
    s = pd.Series([1, 2, 3, 4, 5, 100.0])
    assert m.iqr_outliers(s, 1.5).tolist() == [False] * 5 + [True]
    ratio = DF["price_billion"] / DF["area_m2"]
    assert m.iqr_outliers(ratio, 3).sum() > 8                   # also flags a few real luxury flats
    bad = m.iqr_outliers(ratio, 5)
    assert bad.sum() == 8
    E.check("bad_ids", sorted(DF.loc[bad, "listing_id"].tolist()))


def test_stratified_split():
    train, test = m.stratified_split(DF)
    assert len(test) == 400 and len(train) == 1600
    assert set(train.index).isdisjoint(test.index)
    assert test["price_billion"].median() == pytest.approx(train["price_billion"].median(), rel=0.05)
    E.check("test_ids_first", sorted(test["listing_id"])[:10])
