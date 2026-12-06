"""Tests for Day 28. Run: python -m pytest -v"""
import numpy as np
import pandas as pd
import pytest

import performance as m
from checker import Expected
from vinashop import load

E = Expected(__file__)


@pytest.fixture(scope="module")
def items():
    return pd.concat([load("order_items")] * 10, ignore_index=True)


def test_same_results(items):
    expected = m.revenue_loop(items)
    assert m.revenue_apply(items) == pytest.approx(expected)
    assert m.revenue_vectorised(items) == pytest.approx(expected)
    assert m.revenue_numpy(items) == pytest.approx(expected)
    E.check("revenue", m.revenue_vectorised(items))


def test_vectorised_is_much_faster(items):
    slow = m.best_time(m.revenue_loop, items, repeat=1)
    fast = m.best_time(m.revenue_vectorised, items)
    assert fast * 10 < slow, f"vectorised {fast:.4f}s vs loop {slow:.4f}s"


def test_eval():
    out = m.add_revenue_eval(load("order_items"))
    assert "revenue" in out.columns and "revenue" not in load("order_items").columns
    assert out["revenue"].sum() == pytest.approx(m.revenue_vectorised(load("order_items")))


def test_best_time():
    t = m.best_time(sum, range(1000), repeat=5)
    assert isinstance(t, float) and t >= 0


def test_chunked(tmp_path):
    rng = np.random.default_rng(28)
    n = 200_000
    big = pd.DataFrame({
        "order_id": np.arange(n),
        "status": rng.choice(["delivered", "cancelled", "returned", "pending"], n, p=[0.8, 0.1, 0.07, 0.03]),
        "quantity": rng.integers(1, 4, n),
        "unit_price": rng.choice([150_000, 290_000, 1_290_000, 9_490_000], n),
        "discount": rng.choice([0, 0, 0.05, 0.1], n),
        "note": "x" * 20,
    })
    path = tmp_path / "big.csv"
    big.to_csv(path, index=False)
    out = m.revenue_by_status_chunked(path, chunksize=30_000)
    want = (big.quantity * big.unit_price * (1 - big.discount)).groupby(big.status).sum().sort_index().round(2)
    assert list(out.index) == list(want.index)
    np.testing.assert_allclose(out.to_numpy(), want.to_numpy())
