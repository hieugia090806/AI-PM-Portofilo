"""Tests for Day 24. Run: python -m pytest -v"""
import numpy as np
import pandas as pd
import pytest

import validation as m
from checker import Expected
from vinashop import load

E = Expected(__file__)


@pytest.fixture
def tables():
    return load("orders"), load("customers"), load("employees")


@pytest.fixture
def broken(tables):
    o = tables[0].copy()
    o.loc[0, "status"] = "lost"
    o.loc[1, "channel"] = "phone"
    o.loc[2, "customer_id"] = 999
    o.loc[3, "order_date"] = pd.Timestamp("2027-01-01")
    o.loc[4, "shipping_fee"] = -15000
    o.loc[5, "order_id"] = o.loc[6, "order_id"]
    return o


def test_single_checks():
    df = pd.DataFrame({"id": [1, 2, 2, 4], "x": [5, np.nan, 50, 7], "c": ["a", "b", "z", None]})
    assert m.check_unique(df, "id") == {"check": "id is unique", "passed": False, "failed_rows": 2}
    assert m.check_not_null(df, "x")["failed_rows"] == 1
    assert m.check_range(df, "x", 0, 10)["failed_rows"] == 1
    assert m.check_allowed(df, "c", ["a", "b"])["failed_rows"] == 1
    assert m.check_columns(df, ["id", "y", "z"])["failed_rows"] == 2


def test_foreign_key():
    child = pd.DataFrame({"pid": [1, 2, 9, None]})
    parent = pd.DataFrame({"id": [1, 2, 3]})
    assert m.check_foreign_key(child, "pid", parent, "id") == {
        "check": "pid exists in parent.id", "passed": False, "failed_rows": 1}


def test_clean_data_passes(tables):
    report = m.validate_orders(*tables)
    assert list(report.columns) == ["check", "passed", "failed_rows"] and len(report) == 9
    assert report["passed"].all(), report


def test_broken_data_fails(broken, tables):
    report = m.validate_orders(broken, tables[1], tables[2])
    E.check("broken_report", report)
    assert report["failed_rows"].sum() == 7
