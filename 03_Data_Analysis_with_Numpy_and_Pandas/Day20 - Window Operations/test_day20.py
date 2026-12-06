"""Tests for Day 20. Run: python -m pytest -v (compare with SQL Days 21 and 22!)"""
import pytest

import window_ops as m
from checker import Expected
from vinashop import load

E = Expected(__file__)


@pytest.fixture
def orders():
    return load("orders")


def test_order_sequence(orders):
    out = m.order_sequence(orders)
    assert out.groupby("customer_id")["order_seq"].min().eq(1).all()
    E.check("order_sequence", out.loc[out["customer_id"] <= 5, ["customer_id", "order_id", "order_seq"]])


def test_days_since_previous(orders):
    out = m.days_since_previous(orders)
    E.check("days_since_previous", out.loc[out["customer_id"] <= 3, ["customer_id", "order_id", "days_since_prev"]])


def test_price_rank():
    p = load("products")
    out = m.price_rank_in_category(p)
    assert list(out["product_id"]) == list(p["product_id"])
    E.check("price_rank", out[["product_id", "category_id", "price_rank"]])


def test_top_n_per_category():
    E.check("top2", m.top_n_per_category(load("products")))


def test_running_spend(orders):
    out = m.running_spend(load("payments"), orders, 11)
    assert out["running_total"].iloc[-1] == out["amount"].sum()
    E.check("running_spend", out)


def test_first_orders(orders):
    out = m.first_orders(orders)
    assert len(out) == 52 and out["customer_id"].is_unique
    E.check("first_orders", out)


def test_spend_quartile(orders):
    out = m.spend_quartile(load("payments"), orders)
    assert out["quartile"].value_counts().sort_index().tolist() == [13, 13, 13, 13]
    assert out["quartile"].iloc[0] == 1
    E.check("spend_quartile", out)
