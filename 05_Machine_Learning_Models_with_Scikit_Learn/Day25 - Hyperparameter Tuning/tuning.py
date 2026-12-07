"""Day 25: Grid search, random search and nested cross validation on the churn data.

Fill in every TODO, then run: python -m pytest -v
"""
import sys
from pathlib import Path

import pandas as pd
from scipy.stats import loguniform, randint
from sklearn.ensemble import HistGradientBoostingClassifier, RandomForestClassifier
from sklearn.model_selection import GridSearchCV, RandomizedSearchCV, StratifiedKFold, cross_val_score

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))  # find mldata.py when run directly
from mldata import churn_xy  # noqa: E402

CV = StratifiedKFold(3, shuffle=True, random_state=0)
FOREST_GRID = {"max_depth": [4, 8, None], "min_samples_leaf": [1, 10]}


def grid_search_forest(X, y, grid=FOREST_GRID):
    """Fitted GridSearchCV(RandomForestClassifier(n_estimators=100, random_state=0), grid, cv=CV, scoring="roc_auc")."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def random_search_boosting(X, y, n_iter=8, seed=0):
    """Fitted RandomizedSearchCV of HistGradientBoostingClassifier(random_state=0) with
    learning_rate ~ loguniform(0.01, 0.5), max_leaf_nodes ~ randint(4, 64), max_iter ~ randint(50, 300),
    n_iter=n_iter, random_state=seed, cv=CV, scoring="roc_auc"."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def results_table(search, k=5):
    """DataFrame with columns params, mean_test_score, std_test_score for the k best combinations (best first)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def nested_cv_auc(X, y, grid=None):
    """Mean of cross_val_score(GridSearchCV(RandomForestClassifier(n_estimators=100, random_state=0), grid,
    cv=CV, scoring="roc_auc"), X, y, cv=StratifiedKFold(3, shuffle=True, random_state=1), scoring="roc_auc")."""
    grid = grid or {"max_depth": [4, 8], "min_samples_leaf": [10]}
    # TODO
    raise NotImplementedError("TODO: implement this")


if __name__ == "__main__":
    X, y = churn_xy()
    gs = grid_search_forest(X, y)
    print("grid search best:", gs.best_params_, round(gs.best_score_, 4))
    rs = random_search_boosting(X, y)
    with pd.option_context("display.max_colwidth", 90, "display.width", 200, "display.max_columns", 5):
        print(results_table(rs, 3))
    print("nested CV AUC of the tuning procedure:", round(nested_cv_auc(X, y), 4))
