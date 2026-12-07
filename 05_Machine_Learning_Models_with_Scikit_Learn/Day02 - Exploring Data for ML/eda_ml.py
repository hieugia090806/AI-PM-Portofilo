"""Day 02: Exploring a dataset before modelling (Ho Chi Minh City apartment listings).

Fill in every TODO, then run: python -m pytest -v
"""
import sys
from pathlib import Path

import pandas as pd
from sklearn.model_selection import train_test_split

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))  # find mldata.py when run directly
from mldata import load  # noqa: E402

TARGET = "price_billion"
DROP = ["listing_id", "listed_date"]


def missing_report(df):
    """Series: fraction of missing values for columns that have any, sorted from largest to smallest."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def feature_types(df, target=TARGET, drop=DROP):
    """(numeric column names, categorical column names) as lists, in df's column order,
    leaving out the target and the `drop` columns."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def target_summary(y):
    """{"mean": ..., "median": ..., "skew": ...} as floats."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def correlations_with_target(df, target=TARGET, drop=DROP):
    """Pearson correlation of every numeric feature with the target, sorted by absolute value (largest first)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def iqr_outliers(s, k=3.0):
    """Boolean Series: True where s is outside [Q1 - k IQR, Q3 + k IQR]."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def stratified_split(df, target=TARGET, test_size=0.2, bins=5, seed=42):
    """(train, test) with the test set stratified on pd.qcut(target, bins)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


if __name__ == "__main__":
    df = load("houses_hcm")
    print("missing:\n", missing_report(df).round(3))
    print("numeric / categorical:", feature_types(df))
    print("target:", {k: round(v, 2) for k, v in target_summary(df[TARGET]).items()})
    print("correlations:\n", correlations_with_target(df).round(3))
    bad = iqr_outliers(df[TARGET] / df["area_m2"], k=5)
    print(f"{bad.sum()} listings with an impossible price per m²:", df.loc[bad, "listing_id"].tolist())
