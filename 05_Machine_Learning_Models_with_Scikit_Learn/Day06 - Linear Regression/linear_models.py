"""Day 06: Linear regression on log apartment prices, metrics and interpretation.

Fill in every TODO, then run: python -m pytest -v
"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import train_test_split

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))  # find mldata.py when run directly
from mldata import houses_clean  # noqa: E402

NUMERIC = ["area_m2", "floor", "building_age", "distance_center_km", "has_balcony"]


def design(df):
    """(X, y): X = NUMERIC columns with missing values filled by the column median, followed by
    district dummies (prefix "district", drop_first=True, dtype=float); y = np.log(price_billion)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def fit_linear(X, y):
    """A fitted LinearRegression."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def coefficients(model, columns):
    """Series of coefficients indexed by column name, sorted from largest to smallest."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def regression_metrics(y_true, y_pred):
    """{"mae": ..., "rmse": ..., "r2": ...} as floats."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def max_difference_from_lstsq(X, y):
    """Largest |difference| between [intercept_, *coef_] from LinearRegression and np.linalg.lstsq
    on X with a leading column of ones (float)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def percent_effect(b):
    """Percentage change in price for a coefficient b of a log price model: 100 (e^b - 1)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


if __name__ == "__main__":
    X, y = design(houses_clean())
    Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.2, random_state=0)
    model = fit_linear(Xtr, ytr)
    print("test metrics on log price:", {k: round(v, 3) for k, v in regression_metrics(yte, model.predict(Xte)).items()})
    coef = coefficients(model, X.columns)
    for name in ["building_age", "distance_center_km", "has_balcony", "district_District 1"]:
        print(f"{name:22} {percent_effect(coef[name]):+6.1f}% price")
