"""Load the course datasets as pandas DataFrames.

    from mldata import load
    houses = load("houses_hcm")          # date columns already parsed
"""
from pathlib import Path

import pandas as pd

DATA_DIR = Path(__file__).resolve().parent / "data"

DATE_COLUMNS = {
    "houses_hcm": ["listed_date"],
    "deliveries": ["order_time"],
}

TABLES = ["houses_hcm", "customers_churn", "reviews_text", "transactions", "deliveries"]


def load(name: str) -> pd.DataFrame:
    """Return data/<name>.csv as a DataFrame with its date columns parsed."""
    if name not in TABLES:
        raise ValueError(f"Unknown table {name!r}. Choose one of: {', '.join(TABLES)}")
    return pd.read_csv(DATA_DIR / f"{name}.csv", parse_dates=DATE_COLUMNS.get(name, []))


def houses_clean() -> pd.DataFrame:
    """houses_hcm without the obvious data entry errors (price per m² above 0.3 billion VND).
    Day 02 shows how these were found."""
    df = load("houses_hcm")
    return df[df["price_billion"] / df["area_m2"] < 0.3].reset_index(drop=True)


CHURN_CATEGORICAL = ["city", "plan", "payment_method"]


def churn_xy():
    """(X, y) for the churn data, ready for tree models: one hot categories, median filled ratings, all float."""
    df = load("customers_churn")
    X = df.drop(columns=["customer_id", "churned"])
    X["avg_rating_given"] = X["avg_rating_given"].fillna(X["avg_rating_given"].median())
    X = pd.get_dummies(X, columns=CHURN_CATEGORICAL, dtype=float).astype(float)
    return X, df["churned"]
