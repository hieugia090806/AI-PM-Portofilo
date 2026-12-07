"""Tests for Day 01. Run: python -m pytest -v"""
import numpy as np
import pytest

import sk_api as m
from checker import Expected

E = Expected(__file__)


@pytest.fixture
def parts():
    return m.split(m.load_iris_frame())


def test_load():
    df = m.load_iris_frame()
    assert df.shape == (150, 5)
    assert sorted(df["species"].unique()) == ["setosa", "versicolor", "virginica"]
    assert "target" not in df.columns


def test_split_is_stratified(parts):
    X_train, X_test, y_train, y_test = parts
    assert len(X_test) == 38 and len(X_train) == 112
    assert "species" not in X_train.columns
    counts = y_test.value_counts()
    assert counts.max() - counts.min() <= 1
    E.check("test_index", sorted(X_test.index.tolist()))


def test_baseline(parts):
    acc = m.baseline_accuracy(*parts)
    assert acc == pytest.approx(13 / 38) or acc == pytest.approx(12 / 38)


def test_knn(parts):
    X_train, X_test, y_train, y_test = parts
    model = m.fit_knn(X_train, y_train, 5)
    assert model.n_neighbors == 5 and hasattr(model, "classes_")
    scores = m.accuracy_by_k(X_train, X_test, y_train, y_test, [1, 5, 15])
    assert set(scores) == {1, 5, 15}
    assert min(scores.values()) > m.baseline_accuracy(*parts) + 0.5
    E.check("scores", scores)


def test_predict_flower(parts):
    X_train, _, y_train, _ = parts
    model = m.fit_knn(X_train, y_train)
    cols = X_train.columns
    assert m.predict_flower(model, dict(zip(cols, [5.0, 3.5, 1.4, 0.2]))) == "setosa"
    assert m.predict_flower(model, dict(zip(cols, [6.9, 3.1, 5.8, 2.2]))) == "virginica"
