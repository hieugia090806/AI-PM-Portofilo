"""Day 04: Pipelines that go from raw listing rows to a price prediction.

Fill in every TODO, then run: python -m pytest -v
"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.base import clone
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import Ridge
from sklearn.model_selection import cross_val_score, train_test_split
from sklearn.pipeline import Pipeline, make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))  # find mldata.py when run directly
from mldata import houses_clean  # noqa: E402

NUMERIC = ["area_m2", "bedrooms", "bathrooms", "floor", "building_age", "distance_center_km", "has_balcony"]
CATEGORICAL = ["district", "furnished", "legal_status"]
FEATURES = NUMERIC + CATEGORICAL
TARGET = "price_billion"


def preprocessor():
    """The Day 03 ColumnTransformer (already done)."""
    return ColumnTransformer([
        ("num", make_pipeline(SimpleImputer(strategy="median"), StandardScaler()), NUMERIC),
        ("cat", make_pipeline(SimpleImputer(strategy="most_frequent"),
                              OneHotEncoder(handle_unknown="ignore", sparse_output=False)), CATEGORICAL),
    ])


def make_model_pipeline(model=None):
    """Pipeline with steps ("prep", preprocessor()) and ("model", model); model defaults to Ridge(alpha=1.0)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def fit_and_r2(pipe, train, test):
    """Fit on train[FEATURES], train[TARGET]; return R² on the test set (float)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def feature_names(pipe):
    """List of feature names produced by the fitted "prep" step."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def cv_rmse(pipe, df, cv=5):
    """Mean RMSE (positive float) of cross_val_score with scoring="neg_root_mean_squared_error"."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def with_alpha(pipe, alpha):
    """An unfitted clone of pipe whose model has the given alpha."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def predict_listing(pipe, listing):
    """Predicted price (float) for one listing given as a dict of FEATURES."""
    # TODO
    raise NotImplementedError("TODO: implement this")


if __name__ == "__main__":
    df = houses_clean()
    train, test = train_test_split(df, test_size=0.2, random_state=0)
    pipe = make_model_pipeline()
    print("test R²:", round(fit_and_r2(pipe, train, test), 3))
    print("CV RMSE (billion VND):", round(cv_rmse(make_model_pipeline(), df), 3))
    flat = {"area_m2": 70, "bedrooms": 2, "bathrooms": 2, "floor": 12, "building_age": 3, "distance_center_km": 8,
            "has_balcony": 1, "district": "District 7", "furnished": "basic", "legal_status": "pink_book"}
    print("70 m² in District 7:", round(predict_listing(pipe, flat), 2), "billion VND")
