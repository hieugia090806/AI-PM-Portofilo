"""Load the VinaShop practice data (the same store as the SQL course) as pandas DataFrames.

    from vinashop import load
    orders = load("orders")            # dates already parsed
"""
from pathlib import Path

import pandas as pd

DATA_DIR = Path(__file__).resolve().parent / "data"

DATE_COLUMNS = {
    "customers": ["signup_date"],
    "products": ["launched_date"],
    "employees": ["hire_date"],
    "orders": ["order_date"],
    "payments": ["paid_at"],
    "reviews": ["created_at"],
    "events": ["event_time"],
    "air_quality_hcm": ["timestamp"],
}

DTYPES = {
    "customers": {"phone": str},     # keep the leading 0 of phone numbers (see Day 10)
}

TABLES = ["cities", "customers", "categories", "products", "employees", "orders", "order_items",
          "payments", "reviews", "events", "churn_predictions", "air_quality_hcm"]


def load(name: str) -> pd.DataFrame:
    """Return data/<name>.csv as a DataFrame with its date columns parsed."""
    if name not in TABLES:
        raise ValueError(f"Unknown table {name!r}. Choose one of: {', '.join(TABLES)}")
    return pd.read_csv(DATA_DIR / f"{name}.csv", parse_dates=DATE_COLUMNS.get(name, []), dtype=DTYPES.get(name))


def path(name: str) -> Path:
    """Path of a CSV file in data/ (for days where you read the file yourself)."""
    return DATA_DIR / name
