"""Day 03: Imputing, scaling and encoding with transformers fitted on the training set only.

Fill in every TODO, then run: python -m pytest -v
"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, OrdinalEncoder, StandardScaler

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))  # find mldata.py when run directly
from mldata import houses_clean  # noqa: E402

NUMERIC = ["area_m2", "bedrooms", "bathrooms", "floor", "building_age", "distance_center_km", "has_balcony"]
CATEGORICAL = ["district", "furnished", "legal_status"]


def impute_and_scale(train, test):
    """Fit SimpleImputer(median) then StandardScaler on train; return (train_array, test_array)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def one_hot(train, test):
    """OneHotEncoder(handle_unknown="ignore", sparse_output=False) fitted on train.
    Return (train_array, test_array, list of feature names)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def ordinal_furnished(s):
    """Encode a furnished Series with none=0, basic=1, full=2 using OrdinalEncoder. Return a 1D array."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def build_preprocessor(numeric=NUMERIC, categorical=CATEGORICAL):
    """ColumnTransformer: numeric -> median imputer + scaler, categorical -> most frequent imputer + one hot
    (handle_unknown="ignore", sparse_output=False). Name the parts "num" and "cat"."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def fit_transform_split(pre, train, test):
    """Fit pre on train only; return (transformed train, transformed test)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def leaky_vs_clean_means(train, test, col):
    """(clean, leaky): mean of the standardised test column when StandardScaler is fitted on
    train only (clean) versus on train and test together (leaky). Floats."""
    # TODO
    raise NotImplementedError("TODO: implement this")


if __name__ == "__main__":
    df = houses_clean()
    train, test = train_test_split(df, test_size=0.2, random_state=0)
    pre = build_preprocessor()
    Xtr, Xte = fit_transform_split(pre, train, test)
    print("shapes:", Xtr.shape, Xte.shape)
    print("first feature names:", list(pre.get_feature_names_out())[:9])
    print("ordinal furnished:", ordinal_furnished(df["furnished"].head(5)), df["furnished"].head(5).tolist())
