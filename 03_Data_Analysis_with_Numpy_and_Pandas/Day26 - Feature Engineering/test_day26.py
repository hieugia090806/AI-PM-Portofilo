"""Tests for Day 26. Run: python -m pytest -v"""
import pandas as pd
import pytest

import features as m
from checker import Expected
from vinashop import load

E = Expected(__file__)


@pytest.fixture(scope="module")
def data():
    return {t: load(t) for t in ["customers", "cities", "orders", "payments", "churn_predictions"]}


def test_rfm_table(data):
    rfm = m.rfm_table(data["orders"], data["payments"])
    assert list(rfm.columns) == ["recency_days", "frequency", "monetary"] and rfm.index.name == "customer_id"
    E.check("rfm_table", rfm)


def test_rfm_scores(data):
    s = m.rfm_scores(m.rfm_table(data["orders"], data["payments"]))
    for col in ["r_score", "f_score", "m_score"]:
        assert set(s[col]) == {1, 2, 3, 4, 5}
    assert s.loc[s["recency_days"].idxmin(), "r_score"] == 5
    E.check("rfm_scores", s[["r_score", "f_score", "m_score"]])


def test_one_hot_region(data):
    oh = m.one_hot_region(data["customers"], data["cities"])
    assert list(oh.columns) == ["customer_id", "region_Central", "region_North", "region_South"]
    assert (oh.drop(columns="customer_id").sum(axis=1) == 1).all()


def test_standardise(data):
    df = pd.DataFrame({"a": [1.0, 2.0, 3.0], "b": [10, 10, 40]})
    out = m.standardise(df, ["a"])
    assert out["a"].tolist() == [-1.2247, 0.0, 1.2247] and df["a"].tolist() == [1.0, 2.0, 3.0]


def test_hash_split():
    out = m.hash_split(pd.Series(range(1, 21)))
    assert out.value_counts().to_dict() == {"train": 16, "test": 4}


def test_feature_table(data):
    t = m.build_feature_table(**{k if k != "churn_predictions" else "churn": v for k, v in data.items()})
    assert len(t) == 52 and t["customer_id"].is_unique
    assert "churn_score" not in t.columns and "predicted_churn" not in t.columns, "never leak model outputs as features"
    E.check("feature_table", t)
