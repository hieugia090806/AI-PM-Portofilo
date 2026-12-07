"""Day 10 (milestone): An end to end apartment price model with model comparison and a model card.

Fill in every TODO, then run: python -m pytest -v   and   python price_model.py
"""
import json
import sys
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
import sklearn
from sklearn.compose import ColumnTransformer, TransformedTargetRegressor
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LinearRegression, Ridge
from sklearn.metrics import (mean_absolute_error, mean_absolute_percentage_error, mean_squared_error,
                             r2_score)
from sklearn.model_selection import KFold, cross_val_score, train_test_split
from sklearn.neighbors import KNeighborsRegressor
from sklearn.pipeline import Pipeline, make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.tree import DecisionTreeRegressor

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))  # find mldata.py when run directly
from mldata import houses_clean  # noqa: E402

NUMERIC = ["area_m2", "bedrooms", "bathrooms", "floor", "building_age", "distance_center_km", "has_balcony"]
CATEGORICAL = ["district", "furnished", "legal_status"]
FEATURES = NUMERIC + CATEGORICAL
TARGET = "price_billion"
CV = KFold(5, shuffle=True, random_state=0)


def preprocessor():
    return ColumnTransformer([
        ("num", make_pipeline(SimpleImputer(strategy="median"), StandardScaler()), NUMERIC),
        ("cat", make_pipeline(SimpleImputer(strategy="most_frequent"),
                              OneHotEncoder(handle_unknown="ignore", sparse_output=False)), CATEGORICAL),
    ])


def build_model(regressor):
    """TransformedTargetRegressor(regressor=Pipeline([("prep", preprocessor()), ("model", regressor)]),
    func=np.log, inverse_func=np.exp)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def compare_models(train, candidates, cv=CV):
    """DataFrame indexed by candidate name with columns rmse_mean and rmse_std (positive RMSE in billions,
    from cross_val_score of build_model(regressor) with scoring="neg_root_mean_squared_error"),
    sorted by rmse_mean (best first). `candidates` is a dict name -> regressor."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def final_evaluation(model, train, test):
    """Fit model on train, then return {"rmse", "mae", "r2", "mape"} on the test set (floats)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def save_model(model, path):
    """joblib.dump the model to path."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def load_model(path):
    """Load a model saved with save_model."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def write_model_card(path, name, cv_table, test_metrics, n_train):
    """Write and return a dict as JSON with keys: model, features, target, n_train, cv_rmse (the chosen
    model's rmse_mean), test (the metrics dict), sklearn_version."""
    # TODO
    raise NotImplementedError("TODO: implement this")


if __name__ == "__main__":
    df = houses_clean()
    train, test = train_test_split(df, test_size=0.2, random_state=42)
    candidates = {"linear": LinearRegression(), "ridge": Ridge(1.0), "knn": KNeighborsRegressor(10),
                  "tree": DecisionTreeRegressor(max_depth=8, random_state=0)}
    table = compare_models(train, candidates)
    print(table.round(3))
    best = table.index[0]
    model = build_model(candidates[best])
    metrics = final_evaluation(model, train, test)
    here = Path(__file__).parent
    save_model(model, here / "price_model.joblib")
    print(json.dumps(write_model_card(here / "price_model_card.json", best, table, metrics, len(train)), indent=2))
