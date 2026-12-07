"""Tests for Day 28. Run: python -m pytest -v"""
import joblib
import pytest

import serving as m
from checker import Expected
from mldata import houses_clean

E = Expected(__file__)
GOOD = {"area_m2": 70, "bedrooms": 2, "bathrooms": 2, "floor": 12, "building_age": 3, "distance_center_km": 8,
        "has_balcony": 1, "district": "District 7", "furnished": "basic", "legal_status": "pink_book"}


@pytest.fixture(scope="module")
def model(tmp_path_factory):
    path = tmp_path_factory.mktemp("models") / "price.joblib"
    model = m.train_and_save(path, houses_clean())
    assert path.exists()
    return joblib.load(path)


def test_validate_good():
    assert m.validate_payload(GOOD) == []
    assert m.validate_payload({**GOOD, "area_m2": 70.5}) == []


def test_validate_errors():
    p = {**GOOD, "area_m2": -5, "bedrooms": "two", "district": "Hoan Kiem", "colour": "red"}
    del p["floor"]
    assert m.validate_payload(p) == [
        "area_m2 must be between 15 and 500",
        "bedrooms must be a number",
        "missing field: floor",
        "district must be one of: " + ", ".join(m.DISTRICTS),
        "unknown field: colour",
    ]
    assert m.validate_payload({**GOOD, "has_balcony": True}) == ["has_balcony must be a number"]


def test_predict_one(model):
    out = m.predict_one(model, GOOD)
    assert set(out) == {"price_billion", "model_version"}
    assert out["model_version"] == m.MODEL_VERSION
    assert 2 < out["price_billion"] < 10
    E.check("price", out["price_billion"])
    with pytest.raises(ValueError, match="area_m2 must be between"):
        m.predict_one(model, {**GOOD, "area_m2": 1000})


def test_predict_batch(model):
    res = m.predict_batch(model, [GOOD, {**GOOD, "furnished": "luxury"}, {**GOOD, "area_m2": 120}])
    assert len(res) == 3
    assert "price_billion" in res[0] and "price_billion" in res[2]
    assert res[1] == {"error": "furnished must be one of: none, basic, full"}
    assert res[2]["price_billion"] > res[0]["price_billion"]


def test_model_card():
    card = m.model_card({"r2": 0.9}, "2026-12-07")
    assert card["model_version"] == m.MODEL_VERSION and card["metrics"] == {"r2": 0.9}
    assert card["created"] == "2026-12-07" and card["target"] == "price_billion"
    assert card["features"] == m.FEATURES and "not a valuation" in card["intended_use"]
