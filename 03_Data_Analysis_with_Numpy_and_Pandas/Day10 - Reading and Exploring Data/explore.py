"""Day 10: Reading and exploring data. The CSV files are in the top folder's data/ directory.

Fill in every TODO, then run: python -m pytest -v
"""
import pandas as pd


def read_orders(path):
    """Read orders.csv with order_date parsed as datetimes (parse_dates)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def read_customers_keep_phone(path):
    """Read customers.csv so phone numbers KEEP their leading 0 (read phone as text: dtype={'phone': str})."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def read_columns(path, columns):
    """Read only the given columns (usecols), in the given order."""
    # TODO: usecols only filters; reorder with [columns] afterwards
    raise NotImplementedError("TODO: implement this")


def missing_report(df):
    """A Series: number of missing values per column, only columns with at least one, largest first."""
    # TODO: df.isna().sum()
    raise NotImplementedError("TODO: implement this")


def status_counts(orders):
    """How many orders per status, most common first (value_counts)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def status_shares(orders):
    """Share of orders per status in %, rounded to 1 decimal (value_counts(normalize=True))."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def price_summary(products):
    """describe() of the price, cost and stock columns, rounded to 1 decimal."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def date_range_of(orders):
    """(first order date, last order date) as a tuple of Timestamps."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def save_status_report(orders, out_path):
    """Write a CSV with columns status and orders (counts), most common first, without the index."""
    # TODO: value_counts -> rename_axis / reset_index(name=...) -> to_csv(index=False)
    raise NotImplementedError("TODO: implement this")


if __name__ == "__main__":
    import sys
    from pathlib import Path as _Path
    sys.path.insert(0, str(_Path(__file__).resolve().parents[1]))   # find vinashop.py in the top folder
    from vinashop import path
    orders = read_orders(path("orders.csv"))
    print(orders.head(), orders.dtypes, status_counts(orders), sep="\n\n")
