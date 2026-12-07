"""Day 05: Writing your own scikit-learn transformers.

Fill in every TODO, then run: python -m pytest -v
"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.base import BaseEstimator, TransformerMixin
from sklearn.preprocessing import FunctionTransformer

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))  # find mldata.py when run directly
from mldata import houses_clean  # noqa: E402


class RatioFeatures(BaseEstimator, TransformerMixin):
    """Add area_per_bedroom = area_m2 / bedrooms and bath_per_bed = bathrooms / bedrooms."""

    def fit(self, X, y=None):
        return self

    def transform(self, X):
        # TODO: return a copy of X with the two new columns
        raise NotImplementedError("TODO: implement this")


class QuantileClipper(BaseEstimator, TransformerMixin):
    """Clip every column to quantiles learned on the training data."""

    def __init__(self, lower=0.01, upper=0.99):
        self.lower = lower
        self.upper = upper

    def fit(self, X, y=None):
        """Learn self.lower_ and self.upper_ (one value per column, as Series) and return self."""
        # TODO
        raise NotImplementedError("TODO: implement this")
        return self

    def transform(self, X):
        """Clip each column of X between its learned limits (return a DataFrame)."""
        # TODO
        raise NotImplementedError("TODO: implement this")


class SmoothedTargetEncoder(BaseEstimator, TransformerMixin):
    """Replace a categorical column by the smoothed mean of the target in each category."""

    def __init__(self, column="district", m=10.0):
        self.column = column
        self.m = m

    def fit(self, X, y):
        """Learn global_mean_ (float) and mapping_ (dict category -> (n·mean + m·global) / (n + m))."""
        # TODO
        raise NotImplementedError("TODO: implement this")
        return self

    def transform(self, X):
        """Copy of X where self.column holds the encoded floats (unseen categories -> global_mean_)."""
        # TODO
        raise NotImplementedError("TODO: implement this")


def log_transformer():
    """FunctionTransformer applying np.log1p, with np.expm1 as the inverse."""
    # TODO
    raise NotImplementedError("TODO: implement this")


if __name__ == "__main__":
    df = houses_clean()
    print(RatioFeatures().fit_transform(df[["area_m2", "bedrooms", "bathrooms"]]).head(3))
    enc = SmoothedTargetEncoder("district", m=20).fit(df[["district"]], df["price_billion"])
    print("encoded districts:", {k: round(v, 2) for k, v in sorted(enc.mapping_.items(), key=lambda kv: -kv[1])})
