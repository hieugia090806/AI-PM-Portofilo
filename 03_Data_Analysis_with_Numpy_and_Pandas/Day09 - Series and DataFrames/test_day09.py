"""Tests for Day 09. Run: python -m pytest -v"""
import pandas as pd
import pytest

import pandas_basics as m
from checker import Expected

E = Expected(__file__)
NAMES = ["Wireless Mouse", "Rice Cooker", "Clean Code", "Air Fryer"]
PRICES = [290_000, 1_290_000, 380_000, 2_190_000]
STOCKS = [120, 35, 60, 18]


@pytest.fixture
def df():
    return pd.DataFrame({"product": NAMES, "price": PRICES, "stock": STOCKS})


def test_price_series():
    s = m.price_series(dict(zip(NAMES, PRICES)))
    assert isinstance(s, pd.Series) and s.name == "price"
    assert s["Rice Cooker"] == 1_290_000


def test_products_frame(df):
    out = m.products_frame(NAMES, PRICES, STOCKS)
    pd.testing.assert_frame_equal(out, df)


def test_frame_info(df):
    info = m.frame_info(df)
    assert info["rows"] == 4 and info["columns"] == ["product", "price", "stock"]
    assert info["dtypes"]["price"] == "int64"


def test_with_stock_value_does_not_modify(df):
    out = m.with_stock_value(df)
    assert "stock_value" not in df.columns
    E.check("with_stock_value", out)


def test_index_and_loc(df):
    indexed = m.indexed_by_product(df)
    assert indexed.index.name == "product" and "product" not in indexed.columns
    assert m.price_of(indexed, "Clean Code") == 380_000


def test_series_summary():
    s = pd.Series(dict(zip(NAMES, PRICES)))
    assert m.series_summary(s) == {"mean": 1_037_500.0, "max": 2_190_000, "most_expensive": "Air Fryer"}


def test_most_valuable_first(df):
    out = m.most_valuable_first(df)
    assert list(out.columns) == ["product", "price", "stock"]
    E.check("most_valuable_first", out)


def test_combine_stock():
    a = pd.Series({"mouse": 10, "keyboard": 4})
    b = pd.Series({"keyboard": 6, "headset": 3})
    out = m.combine_stock(a, b)
    assert out.to_dict() == {"headset": 3, "keyboard": 10, "mouse": 10}
