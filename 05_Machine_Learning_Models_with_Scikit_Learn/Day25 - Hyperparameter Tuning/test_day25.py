"""Tests for Day 25. Run: python -m pytest -v"""
import pytest
from sklearn.model_selection import GridSearchCV, RandomizedSearchCV

import tuning as m
from mldata import churn_xy

X, Y = churn_xy()


@pytest.fixture(scope="module")
def grid():
    return m.grid_search_forest(X, Y, {"max_depth": [3, 8], "min_samples_leaf": [10]})


def test_grid_search(grid):
    assert isinstance(grid, GridSearchCV)
    assert len(grid.cv_results_["params"]) == 2
    assert grid.best_params_["max_depth"] == 8
    assert 0.78 < grid.best_score_ < 0.85
    assert hasattr(grid.best_estimator_, "estimators_")         # refitted on all data


def test_random_search():
    rs = m.random_search_boosting(X, Y, n_iter=4, seed=1)
    assert isinstance(rs, RandomizedSearchCV)
    lrs = [p["learning_rate"] for p in rs.cv_results_["params"]]
    assert len(lrs) == 4 and all(0.01 <= v <= 0.5 for v in lrs)
    assert 0.75 < rs.best_score_ < 0.85


def test_results_table(grid):
    table = m.results_table(grid, 2)
    assert list(table.columns) == ["params", "mean_test_score", "std_test_score"]
    assert table["mean_test_score"].is_monotonic_decreasing
    assert table.loc[0, "mean_test_score"] == pytest.approx(grid.best_score_)


def test_nested(grid):
    nested = m.nested_cv_auc(X, Y, {"max_depth": [3, 8], "min_samples_leaf": [10]})
    assert 0.77 < nested < 0.85
