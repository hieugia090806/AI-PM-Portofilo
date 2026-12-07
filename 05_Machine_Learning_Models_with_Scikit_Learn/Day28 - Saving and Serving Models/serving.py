"""Day 28: Saving a model, validating requests and serving predictions.

Fill in every TODO, then run: python -m pytest -v
"""
import sys
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
import sklearn
from sklearn.compose import ColumnTransformer, TransformedTargetRegressor
from sklearn.impute import SimpleImputer
from sklearn.linear_model import Ridge
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))  # find mldata.py when run directly
from mldata import houses_clean  # noqa: E402

MODEL_VERSION = "price-ridge-1.0"
NUMERIC = ["area_m2", "bedrooms", "bathrooms", "floor", "building_age", "distance_center_km", "has_balcony"]
CATEGORICAL = ["district", "furnished", "legal_status"]
FEATURES = NUMERIC + CATEGORICAL
DISTRICTS = ["Binh Tan", "Binh Thanh", "District 1", "District 10", "District 12", "District 3", "District 7",
             "Go Vap", "Nha Be", "Phu Nhuan", "Tan Binh", "Thu Duc"]
SCHEMA = {  # numeric fields: (min, max); categorical fields: allowed values
    "area_m2": (15, 500), "bedrooms": (1, 10), "bathrooms": (1, 10), "floor": (1, 80), "building_age": (0, 80),
    "distance_center_km": (0, 50), "has_balcony": (0, 1),
    "district": DISTRICTS, "furnished": ["none", "basic", "full"], "legal_status": ["pink_book", "pending"],
}


def build_model():
    """The Day 10 model (already done)."""
    pre = ColumnTransformer([("num", make_pipeline(SimpleImputer(strategy="median"), StandardScaler()), NUMERIC),
                             ("cat", OneHotEncoder(handle_unknown="ignore"), CATEGORICAL)])
    return TransformedTargetRegressor(regressor=make_pipeline(pre, Ridge(1.0)), func=np.log, inverse_func=np.exp)


def train_and_save(path, df):
    """Fit build_model() on df[FEATURES], df["price_billion"]; joblib.dump it to path; return the model."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def validate_payload(payload):
    """List of error strings, in SCHEMA order, then unknown fields in payload order:
    "missing field: X", "X must be a number", "X must be between A and B", "X must be one of: a, b, c",
    "unknown field: X". Booleans are not numbers. An empty list means the payload is valid."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def predict_one(model, payload):
    """{"price_billion": prediction rounded to 3 decimals, "model_version": MODEL_VERSION}.
    Raise ValueError("; ".join(errors)) when the payload is invalid."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def predict_batch(model, payloads):
    """One dict per payload: the predict_one result, or {"error": message} for invalid payloads."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def model_card(metrics, created):
    """{"model_version", "sklearn_version", "features", "target": "price_billion", "metrics", "created",
    "intended_use": "Price estimates for apartments in Ho Chi Minh City; not a valuation."}"""
    # TODO
    raise NotImplementedError("TODO: implement this")


if __name__ == "__main__":
    here = Path(__file__).parent
    model = train_and_save(here / "price_model.joblib", houses_clean())
    good = {"area_m2": 70, "bedrooms": 2, "bathrooms": 2, "floor": 12, "building_age": 3, "distance_center_km": 8,
            "has_balcony": 1, "district": "District 7", "furnished": "basic", "legal_status": "pink_book"}
    bad = {**good, "area_m2": -5, "district": "Hoan Kiem"}
    for r in predict_batch(joblib.load(here / "price_model.joblib"), [good, bad]):
        print(r)
