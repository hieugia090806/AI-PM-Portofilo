"""Tests for Day 18. Run: python -m pytest -v (the numbers match SQL Days 10 and 20)"""
import pandas as pd
import pytest

import sales_report as m
from checker import Expected
from vinashop import load

E = Expected(__file__)


@pytest.fixture(scope="module")
def data():
    return {t: load(t) for t in ["orders", "payments", "order_items", "products", "customers", "reviews", "cities"]}


@pytest.fixture(scope="module")
def c360_truth(data):
    # an independent, slower computation used only to double-check your customer_360
    rows = []
    for cid in data["customers"]["customer_id"]:
        o = data["orders"][data["orders"]["customer_id"] == cid]
        valid = o[o["status"] != "cancelled"]
        spent = data["payments"][data["payments"]["order_id"].isin(o["order_id"])]["amount"].sum()
        r = data["reviews"][data["reviews"]["customer_id"] == cid]["rating"]
        rows.append((cid, len(valid), int(spent), round(r.mean(), 2) if len(r) else None))
    return rows


def test_kpis(data):
    k = m.kpis(data["orders"], data["payments"])
    assert k["orders"] == 300 and k["cancel_rate_pct"] == 9.0
    E.check("kpis", k)


def test_monthly_revenue(data):
    out = m.monthly_revenue(data["payments"])
    assert list(out.columns) == ["revenue", "payments"] and out.index.name == "month"
    E.check("monthly_revenue", out)


def test_top_products(data):
    E.check("top_products", m.top_products(data["order_items"], data["orders"], data["products"]))


def test_customer_360(data, c360_truth):
    c = m.customer_360(data["customers"], data["orders"], data["payments"], data["reviews"])
    assert len(c) == 60
    assert list(c.columns) == ["customer_id", "valid_orders", "total_spent", "avg_rating", "last_order"]
    for (cid, n, spent, rating), row in zip(c360_truth, c.itertuples(index=False)):
        assert (row.customer_id, row.valid_orders, row.total_spent) == (cid, n, spent)
        assert (pd.isna(row.avg_rating) and rating is None) or row.avg_rating == pytest.approx(rating)
    E.check("customer_360", c)


def test_city_leaderboard(data):
    c = m.customer_360(data["customers"], data["orders"], data["payments"], data["reviews"])
    E.check("city_leaderboard", m.city_leaderboard(c, data["customers"], data["cities"]))


def test_write_report(data, tmp_path):
    out = tmp_path / "r.md"
    m.write_report(m.kpis(data["orders"], data["payments"]), m.monthly_revenue(data["payments"]),
                   m.top_products(data["order_items"], data["orders"], data["products"]), out)
    text = out.read_text(encoding="utf-8")
    for heading in ["# VinaShop sales report", "## KPIs", "## Monthly revenue", "## Top products"]:
        assert heading in text
    assert "- orders: 300" in text
