"""Tests for Day 30. Run: python -m pytest -v"""
import numpy as np
import pandas as pd
import pytest

import churn_project as m
from checker import Expected

E = Expected(__file__)


@pytest.fixture(scope="module")
def data():
    return m.load_data()


@pytest.fixture(scope="module")
def history_future(data):
    valid = data["orders"][data["orders"]["status"] != "cancelled"]
    return valid[valid["order_date"] <= m.CUTOFF], valid[valid["order_date"] > m.CUTOFF]


def test_split_by_time(data, history_future):
    h, f = m.split_by_time(data["orders"])
    assert h["order_date"].max() <= m.CUTOFF < f["order_date"].min()
    assert len(h) == len(history_future[0]) and len(f) == len(history_future[1])


def test_make_labels(history_future):
    labels = m.make_labels(*history_future)
    assert labels.name == "churned" and labels.index.name == "customer_id"
    E.check("labels", labels)


def test_features_use_history_only(data, history_future):
    f = m.make_features(data["customers"], data["cities"], history_future[0], data["order_items"],
                        data["payments"], data["reviews"])
    assert list(f.columns) == m.FEATURES and f.index.is_monotonic_increasing
    assert (f["recency_days"] >= 0).all(), "recency must be measured at the cutoff, not today"
    assert f["frequency"].sum() == len(history_future[0])
    E.check("features", f)


def test_build_dataset(data):
    t = m.build_dataset(data)
    assert set(t["split"]) == {"train", "test"} and "churned" in t.columns
    E.check("dataset_summary", {"rows": len(t), "test": int((t["split"] == "test").sum()),
                                "churn_rate": round(float(t["churned"].mean()), 3)})


def test_standardise_uses_train_stats():
    train = pd.DataFrame({"a": [1.0, 2.0, 3.0], "b": [5.0, 5.0, 5.0]})
    test = pd.DataFrame({"a": [2.0, 4.0], "b": [5.0, 7.0]})
    tr, te = m.standardise(train, test)
    np.testing.assert_allclose(tr[:, 0], [-1.224745, 0, 1.224745], atol=1e-6)
    np.testing.assert_allclose(te[:, 0], [0, 2.449490], atol=1e-6)
    np.testing.assert_allclose(te[:, 1], [0, 2])


def test_logistic_regression_learns():
    rng = np.random.default_rng(30)
    X = rng.normal(size=(200, 2))
    y = (X[:, 0] - 2 * X[:, 1] + rng.normal(0, 0.5, 200) > 0).astype(int)
    w = m.train_logistic_regression(X, y, epochs=2000)
    assert w.shape == (3,) and w[1] > 0 and w[2] < 0
    p = m.predict_proba(X, w)
    assert m.log_loss(y, p) < m.log_loss(y, np.full(200, 0.5))
    assert m.evaluate(y, p)["accuracy"] > 0.85


def test_evaluate():
    y = np.array([0, 0, 1, 1])
    out = m.evaluate(y, np.array([0.1, 0.6, 0.4, 0.9]))
    assert out == {"accuracy": 0.5, "precision": 0.5, "recall": 0.5, "f1": 0.5, "auc": 0.75}


def test_run(data):
    res = m.run(data)
    assert res["train"]["auc"] > 0.7, "the model should learn something on the training set"
    E.check("run", res)


def test_write_report(data, tmp_path):
    out = tmp_path / "report.md"
    m.write_report(m.run(data), out)
    text = out.read_text(encoding="utf-8")
    for part in ["# VinaShop churn model", "## Data", "## Results", "| train |", "| test |", "## Feature weights"]:
        assert part in text
