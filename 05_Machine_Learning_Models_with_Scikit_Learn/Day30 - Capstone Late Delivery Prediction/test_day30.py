"""Tests for Day 30. Run: python -m pytest -v"""
import pandas as pd
import pytest
from sklearn.linear_model import LogisticRegression

import delivery_model as m
from checker import Expected
from mldata import load

E = Expected(__file__)
RAW = load("deliveries")


@pytest.fixture(scope="module")
def df():
    return m.add_time_features(RAW)


@pytest.fixture(scope="module")
def split(df):
    return m.time_split(df)


def test_time_features(df):
    row = df.iloc[0]
    t = RAW["order_time"].iloc[0]
    assert row["hour"] == t.hour and row["dayofweek"] == t.dayofweek and row["month"] == t.month
    assert set(df["is_peak"].unique()) == {0, 1} and set(df["is_weekend"].unique()) == {0, 1}
    assert df.loc[df["hour"] == 12, "is_peak"].eq(1).all()
    assert "hour" not in RAW.columns                               # original untouched


def test_find_leaks(df):
    assert m.find_leaks(df) == ["actual_delivery_min"]


def test_time_split(split):
    train, test = split
    assert len(train) == 4000 and len(test) == 1000
    assert train["order_time"].max() <= test["order_time"].min()


def test_leaky_vs_honest(split):
    leaky, honest = m.leaky_vs_honest_auc(*split)
    assert leaky > 0.95
    assert 0.75 < honest < 0.9
    E.check("auc", [round(leaky, 6), round(honest, 6)])


def test_compare_time_cv(split):
    cv = m.compare_time_cv(split[0], {"logreg": LogisticRegression(max_iter=2000)})
    assert list(cv.index) == ["logreg"] and 0.75 < cv["logreg"] < 0.9


def test_final_and_drivers(split):
    train, test = split
    pipe = m.build_pipeline(LogisticRegression(max_iter=2000))
    rep = m.final_evaluation(pipe, train, test)
    assert set(rep) == {"auc", "precision", "recall", "f1", "late_rate"}
    assert rep["late_rate"] == pytest.approx(test["late"].mean())
    E.check("final", {k: round(v, 6) for k, v in rep.items()})
    drivers = m.top_drivers(pipe, test, 3)
    assert len(drivers) == 3 and "prep_time_min" in drivers
    assert all(d in m.FEATURES for d in drivers)


def test_report(tmp_path):
    res = {"leaks": ["actual_delivery_min"], "leaky_auc": 0.991, "honest_auc": 0.83,
           "cv": pd.Series({"boosting": 0.85, "logreg": 0.84}), "best": "boosting",
           "test": {"auc": 0.851, "precision": 0.7, "recall": 0.65, "f1": 0.674, "late_rate": 0.44},
           "drivers": ["prep_time_min", "weather_storm"], "n_train": 4000, "n_test": 1000}
    text = m.write_report(tmp_path / "r.md", res)
    assert (tmp_path / "r.md").read_text(encoding="utf-8") == text
    for line in ["# Late Delivery Model Report", "- Leaking columns removed: actual_delivery_min",
                 "- boosting: 0.850", "## Final model: boosting", "- Test ROC AUC: 0.851",
                 "- Precision: 70.0%, recall: 65.0%, F1: 0.674", "1. prep_time_min", "2. weather_storm"]:
        assert line in text
