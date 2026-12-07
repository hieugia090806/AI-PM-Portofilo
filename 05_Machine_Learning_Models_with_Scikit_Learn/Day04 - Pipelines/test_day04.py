"""Tests for Day 04. Run: python -m pytest -v"""
import numpy as np
import pytest
from sklearn.linear_model import Ridge
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsRegressor

import pipelines as m
from checker import Expected
from mldata import houses_clean

E = Expected(__file__)
DF = houses_clean()
TRAIN, TEST = train_test_split(DF, test_size=0.2, random_state=0)
FLAT = {"area_m2": 70, "bedrooms": 2, "bathrooms": 2, "floor": 12, "building_age": 3, "distance_center_km": 8,
        "has_balcony": 1, "district": "District 7", "furnished": "basic", "legal_status": "pink_book"}


def test_pipeline_structure():
    pipe = m.make_model_pipeline()
    assert list(pipe.named_steps) == ["prep", "model"]
    assert isinstance(pipe.named_steps["model"], Ridge)
    knn = m.make_model_pipeline(KNeighborsRegressor())
    assert isinstance(knn[-1], KNeighborsRegressor)


def test_fit_and_r2():
    pipe = m.make_model_pipeline()
    r2 = m.fit_and_r2(pipe, TRAIN, TEST)
    assert 0.6 < r2 < 0.95
    E.check("r2", r2)


def test_feature_names():
    pipe = m.make_model_pipeline()
    m.fit_and_r2(pipe, TRAIN, TEST)
    names = m.feature_names(pipe)
    assert len(names) == 24 and names[0] == "num__area_m2"


def test_cv_rmse():
    rmse = m.cv_rmse(m.make_model_pipeline(), DF)
    assert 0 < rmse < 3
    E.check("cv_rmse", rmse)


def test_with_alpha_is_a_copy():
    pipe = m.make_model_pipeline()
    new = m.with_alpha(pipe, 50.0)
    assert new.named_steps["model"].alpha == 50.0
    assert pipe.named_steps["model"].alpha == 1.0
    assert not hasattr(new.named_steps["model"], "coef_")


def test_predict_listing():
    pipe = m.make_model_pipeline()
    m.fit_and_r2(pipe, TRAIN, TEST)
    price = m.predict_listing(pipe, FLAT)
    assert 2 < price < 8
    bigger = m.predict_listing(pipe, {**FLAT, "area_m2": 120})
    assert bigger > price
    E.check("flat_price", price)
