"""Day 17: Gradient boosting, staged predictions, early stopping and native categorical support.

Fill in every TODO, then run: python -m pytest -v
"""
import sys
from pathlib import Path

import numpy as np
from sklearn.ensemble import GradientBoostingClassifier, HistGradientBoostingClassifier
from sklearn.metrics import roc_auc_score
from sklearn.model_selection import cross_val_score, train_test_split

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))  # find mldata.py when run directly
from mldata import CHURN_CATEGORICAL, churn_xy, load  # noqa: E402


def staged_auc(X_train, X_test, y_train, y_test, n_estimators=200, learning_rate=0.1):
    """Test ROC AUC after each stage of GradientBoostingClassifier(n_estimators, learning_rate,
    max_depth=3, random_state=0)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def best_stage(aucs):
    """(number of trees at the best AUC, best AUC). Stage i in the list has i + 1 trees."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def hgb_early_stopping(X_train, y_train):
    """Fit HistGradientBoostingClassifier(max_iter=1000, learning_rate=0.1, early_stopping=True,
    validation_fraction=0.15, n_iter_no_change=20, random_state=0). Return (model, model.n_iter_)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def learning_rate_table(X_train, X_test, y_train, y_test, rates, n_estimators=300):
    """{learning rate: best_stage(staged_auc(..., n_estimators, rate))}"""
    # TODO
    raise NotImplementedError("TODO: implement this")


def native_categorical_auc(df_train, df_test, target="churned"):
    """Test ROC AUC of HistGradientBoostingClassifier(categorical_features="from_dtype", random_state=0)
    trained on the raw churn columns (drop customer_id and the target) with the CHURN_CATEGORICAL
    columns converted to the pandas "category" dtype."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def compare_cv(models, X, y):
    """{name: mean 5 fold ROC AUC} for a dict of unfitted models."""
    # TODO
    raise NotImplementedError("TODO: implement this")


if __name__ == "__main__":
    X, y = churn_xy()
    parts = train_test_split(X, y, test_size=0.25, stratify=y, random_state=0)
    print("best stage per learning rate:", learning_rate_table(*parts, [1.0, 0.1, 0.03]))
    _, n = hgb_early_stopping(parts[0], parts[2])
    print("HGB early stopping chose", n, "iterations")
    raw = load("customers_churn")
    tr, te = train_test_split(raw, test_size=0.25, stratify=raw["churned"], random_state=0)
    print("HGB with native categories, test AUC:", round(native_categorical_auc(tr, te), 3))
