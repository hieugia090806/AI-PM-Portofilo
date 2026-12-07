"""Day 30 (capstone): Predicting late deliveries with time aware validation, leakage checks and a report.

Fill in every TODO, then run: python -m pytest -v   and   python delivery_model.py
"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import HistGradientBoostingClassifier, RandomForestClassifier
from sklearn.inspection import permutation_importance
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import f1_score, precision_score, recall_score, roc_auc_score
from sklearn.model_selection import TimeSeriesSplit, cross_val_score
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.tree import DecisionTreeClassifier

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))  # find mldata.py when run directly
from mldata import load  # noqa: E402

TARGET = "late"
LEAK = "actual_delivery_min"
NUMERIC = ["distance_km", "items", "weight_kg", "shipper_experience_months", "prep_time_min", "promised_min",
           "hour", "dayofweek", "month", "is_peak", "is_weekend"]
CATEGORICAL = ["district", "weather"]
FEATURES = NUMERIC + CATEGORICAL


def candidates():
    return {"logreg": LogisticRegression(max_iter=2000),
            "tree": DecisionTreeClassifier(max_depth=6, min_samples_leaf=20, random_state=0),
            "forest": RandomForestClassifier(200, min_samples_leaf=5, random_state=0),
            "boosting": HistGradientBoostingClassifier(max_iter=200, learning_rate=0.05, random_state=0)}


def add_time_features(df):
    """Copy of df with hour, dayofweek (Monday=0), month, is_peak (1 if hour in 11, 12, 17, 18, 19)
    and is_weekend (1 if Saturday or Sunday) computed from order_time."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def find_leaks(df, target=TARGET, threshold=0.85):
    """Numeric columns (except the target and order_id) whose max(AUC, 1 - AUC) against the target is >= threshold."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def time_split(df, test_frac=0.2):
    """(train, test): the first rows (in time order) for training, the last test_frac of rows for testing."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def build_pipeline(model):
    """Pipeline([("prep", ColumnTransformer: StandardScaler on NUMERIC, OneHotEncoder(handle_unknown="ignore") on
    CATEGORICAL), ("model", model)])."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def leaky_vs_honest_auc(train, test):
    """(test AUC of DecisionTreeClassifier(max_depth=4, random_state=0) trained on [LEAK, "promised_min"] only,
        test AUC of build_pipeline(LogisticRegression(max_iter=2000)) trained on FEATURES)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def compare_time_cv(train, models):
    """Series name -> mean ROC AUC of cross_val_score(build_pipeline(model), train[FEATURES], train[TARGET],
    cv=TimeSeriesSplit(5), scoring="roc_auc"), sorted best first."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def final_evaluation(pipe, train, test, threshold=0.5):
    """Fit pipe on train; return {"auc", "precision", "recall", "f1", "late_rate"} on test (floats);
    late_rate is the share of late orders in the test set."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def top_drivers(pipe, test, k=5):
    """The k FEATURES with the largest mean permutation importance (scoring="roc_auc", n_repeats=5,
    random_state=0) of a FITTED pipe on test[FEATURES], most important first."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def write_report(path, results):
    """Write and return a Markdown report. results keys: leaks (list), leaky_auc, honest_auc, cv (Series),
    best, test (dict from final_evaluation), drivers (list), n_train, n_test.

    Template:
        # Late Delivery Model Report
        ## Data
        - Training orders: {n_train} (first 80% in time), test orders: {n_test} (last 20%)
        - Leaking columns removed: {comma separated leaks}
        - A model allowed to use them scores ROC AUC {leaky_auc:.3f}, which is impossible at order time.
        ## Model comparison (TimeSeriesSplit CV ROC AUC)
        <one line per model: "- name: 0.812">
        ## Final model: {best}
        - Test ROC AUC: {auc:.3f} (an honest model without the leak: {honest_auc:.3f} with logistic regression)
        - Precision: {precision:.1%}, recall: {recall:.1%}, F1: {f1:.3f}
        - Late orders in the test months: {late_rate:.1%}
        ## Main drivers of lateness
        <numbered list "1. prep_time_min">
    """
    # TODO
    raise NotImplementedError("TODO: implement this")


if __name__ == "__main__":
    df = add_time_features(load("deliveries"))
    leaks = find_leaks(df)
    train, test = time_split(df)
    leaky, honest = leaky_vs_honest_auc(train, test)
    cv = compare_time_cv(train, candidates())
    best = cv.index[0]
    pipe = build_pipeline(candidates()[best])
    rep = final_evaluation(pipe, train, test)
    results = {"leaks": leaks, "leaky_auc": leaky, "honest_auc": honest, "cv": cv, "best": best, "test": rep,
               "drivers": top_drivers(pipe, test), "n_train": len(train), "n_test": len(test)}
    print(write_report(Path(__file__).with_name("delivery_report.md"), results))
