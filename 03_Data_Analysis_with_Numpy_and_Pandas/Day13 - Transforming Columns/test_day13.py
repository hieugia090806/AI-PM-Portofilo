"""Tests for Day 13. Run: python -m pytest -v"""
import inspect

import pandas as pd
import pytest

import transform as m
from checker import Expected
from vinashop import load

E = Expected(__file__)


@pytest.fixture
def products():
    return load("products")


def test_add_margin(products):
    out = m.add_margin(products)
    assert "profit" not in products.columns
    E.check("add_margin", out[["name", "profit", "margin_pct"]])


def test_price_band(products):
    band = m.price_band(products)
    assert band.name == "price_band" and isinstance(band.dtype, pd.CategoricalDtype)
    E.check("price_band_counts", band.value_counts().sort_index())


def test_price_quartile(products):
    q = m.price_quartile(products)
    assert q.value_counts().tolist() == [9, 9, 9, 9]
    E.check("price_quartile", q)


def test_region(products):
    region = m.region_of_customers(load("customers"), load("cities"))
    assert len(region) == 60 and not region.isna().any()
    E.check("region_counts", region.value_counts().sort_index())


def test_line_revenue():
    E.check("line_revenue_head", m.line_revenue(load("order_items")).head(8))


def test_vat_price(products):
    assert ".apply" not in inspect.getsource(m.vat_price).split('"""')[-1], "use np.where, not .apply"
    E.check("vat_price", m.vat_price(products))


def test_age_group():
    out = m.age_group(load("customers"))
    assert out.name == "age_group"
    E.check("age_group_counts", out.value_counts().sort_index())


def test_tidy_columns():
    df = pd.DataFrame(columns=[" Unit Price ", "Order-ID", "customer name"])
    assert list(m.tidy_columns(df).columns) == ["unit_price", "order_id", "customer_name"]
