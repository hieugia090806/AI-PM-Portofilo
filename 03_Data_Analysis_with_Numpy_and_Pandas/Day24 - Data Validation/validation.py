"""Day 24: Data validation: automatic checks before you trust (or train on) data.

Each check returns a dict {'check': name, 'passed': bool, 'failed_rows': int}.
Fill in every TODO, then run: python -m pytest -v
"""
import pandas as pd


def result(check, failed_rows):
    """Helper (given): build a check result."""
    return {"check": check, "passed": int(failed_rows) == 0, "failed_rows": int(failed_rows)}


def check_columns(df, expected_columns):
    """Every expected column is present. failed_rows = number of MISSING columns."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def check_unique(df, column):
    """Values of column are unique. failed_rows = number of rows that are duplicates (duplicated(keep=False))."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def check_not_null(df, column):
    """No missing values. failed_rows = number of NaN."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def check_range(df, column, low, high):
    """All non-missing values within [low, high] (between). failed_rows = values outside."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def check_allowed(df, column, allowed):
    """All non-missing values are in the allowed set. failed_rows = values not allowed."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def check_foreign_key(child, column, parent, parent_column):
    """Every non-missing child[column] exists in parent[parent_column] (referential integrity)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def check_dates_not_future(df, column, today="2026-06-30"):
    """No date after today. failed_rows = dates in the future."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def validate_orders(orders, customers, employees):
    """Run all relevant checks on orders and return them as a DataFrame (columns check, passed, failed_rows):
    columns present (order_id, customer_id, order_date, status, channel), order_id unique, customer_id not null,
    status allowed (pending, shipped, delivered, cancelled, returned), channel allowed (web, app, store),
    shipping_fee between 0 and 50000, customer_id FK to customers.customer_id, employee_id FK to
    employees.employee_id, order_date not in the future. In exactly this order."""
    # TODO
    raise NotImplementedError("TODO: implement this")


if __name__ == "__main__":
    import sys
    from pathlib import Path as _Path
    sys.path.insert(0, str(_Path(__file__).resolve().parents[1]))   # find vinashop.py in the top folder
    from vinashop import load
    print(validate_orders(load("orders"), load("customers"), load("employees")))
