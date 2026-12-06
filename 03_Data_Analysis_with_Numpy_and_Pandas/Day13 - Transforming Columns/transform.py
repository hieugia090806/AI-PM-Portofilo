"""Day 13: Transforming columns: new features, bins, mapping. Fill in every TODO, then run: python -m pytest -v"""
import numpy as np
import pandas as pd


def add_margin(products):
    """New frame with profit = price - cost and margin_pct = profit / price * 100 rounded to 1."""
    # TODO: .assign; a later keyword can use a lambda to see an earlier one: margin_pct=lambda d: ...
    raise NotImplementedError("TODO: implement this")


def price_band(products):
    """A categorical Series named price_band using pd.cut with bins [0, 1_000_000, 10_000_000, inf]
    (right=False) and labels ['budget', 'mid-range', 'premium']."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def price_quartile(products):
    """pd.qcut into 4 equal-sized groups labelled 'Q1'..'Q4' (Q4 = most expensive), named price_quartile."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def region_of_customers(customers, cities):
    """Series aligned with customers: the region of each customer's city, using .map with a city_id -> region Series."""
    # TODO: cities.set_index("city_id")["region"]
    raise NotImplementedError("TODO: implement this")


def line_revenue(order_items):
    """New frame with revenue = quantity * unit_price * (1 - discount), rounded to 0 decimals."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def vat_price(products):
    """Series named price_with_vat: 10% VAT on Electronics categories (category_id 5, 6, 7, 14), 8% on others,
    rounded to 0. Use np.where (vectorised), NOT .apply."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def age_group(customers, year=2026):
    """Series named age_group: 'unknown' (no birth_year), 'under 25', '25-39' or '40+' (age = year - birth_year).
    Use np.select."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def tidy_columns(df):
    """Rename columns to lower snake_case: strip, lower, spaces and dashes -> '_'. e.g. ' Unit Price ' -> 'unit_price'."""
    # TODO: df.rename(columns=func) or df.columns.str...
    raise NotImplementedError("TODO: implement this")


if __name__ == "__main__":
    import sys
    from pathlib import Path as _Path
    sys.path.insert(0, str(_Path(__file__).resolve().parents[1]))   # find vinashop.py in the top folder
    from vinashop import load
    p = load("products")
    print(add_margin(p).head(), price_band(p).value_counts(), sep="\n\n")
