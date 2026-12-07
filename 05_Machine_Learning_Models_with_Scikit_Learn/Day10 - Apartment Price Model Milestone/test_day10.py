"""Tests for Day 10. Run: python -m pytest -v"""
import json

import numpy as np
import pytest
from sklearn.compose import TransformedTargetRegressor
from sklearn.linear_model import LinearRegression, Ridge
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsRegressor

import price_model as m
from checker import Expected
from mldata import houses_clean

E = Expected(__file__)
TRAIN, TEST = train_test_split(houses_clean(), test_size=0.2, random_state=42)


def test_build_model():
    model = m.build_model(Ridge())
    assert isinstance(model, TransformedTargetRegressor)
    model.fit(TRAIN[m.FEATURES], TRAIN[m.TARGET])
    pred = model.predict(TEST[m.FEATURES].head(3))
    assert (pred > 0.5).all() and (pred < 50).all()               # back in billions, not log units


def test_compare_models():
    table = m.compare_models(TRAIN, {"linear": LinearRegression(), "ridge": Ridge(1.0), "knn": KNeighborsRegressor(10)})
    assert list(table.columns) == ["rmse_mean", "rmse_std"]
    assert table["rmse_mean"].is_monotonic_increasing
    assert table.index[-1] == "knn"
    E.check("table", table.round(6))


def test_final_evaluation():
    out = m.final_evaluation(m.build_model(Ridge(1.0)), TRAIN, TEST)
    assert set(out) == {"rmse", "mae", "r2", "mape"}
    assert out["r2"] > 0.85 and out["mape"] < 0.2
    E.check("test_metrics", {k: round(v, 6) for k, v in out.items()})


def test_save_and_load(tmp_path):
    model = m.build_model(Ridge(1.0)).fit(TRAIN[m.FEATURES], TRAIN[m.TARGET])
    path = tmp_path / "model.joblib"
    m.save_model(model, path)
    again = m.load_model(path)
    np.testing.assert_allclose(again.predict(TEST[m.FEATURES]), model.predict(TEST[m.FEATURES]))


def test_model_card(tmp_path):
    table = m.compare_models(TRAIN, {"ridge": Ridge(1.0)})
    metrics = {"rmse": 1.0, "mae": 0.5, "r2": 0.9, "mape": 0.1}
    path = tmp_path / "card.json"
    card = m.write_model_card(path, "ridge", table, metrics, len(TRAIN))
    assert json.loads(path.read_text()) == card
    assert card["model"] == "ridge" and card["n_train"] == len(TRAIN)
    assert card["cv_rmse"] == pytest.approx(table.loc["ridge", "rmse_mean"])
    assert "sklearn_version" in card and card["features"] == m.FEATURES
