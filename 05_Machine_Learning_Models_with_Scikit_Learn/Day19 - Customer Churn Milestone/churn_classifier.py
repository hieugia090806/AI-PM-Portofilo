"""Day 19 (milestone): An end to end churn classifier with model comparison, threshold choice and a report.

Fill in every TODO, then run: python -m pytest -v   and   python churn_classifier.py
"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import HistGradientBoostingClassifier, RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import precision_recall_curve, precision_score, recall_score, roc_auc_score
from sklearn.model_selection import StratifiedKFold, cross_val_predict, cross_val_score, train_test_split
from sklearn.pipeline import Pipeline, make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.tree import DecisionTreeClassifier

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))  # find mldata.py when run directly
from mldata import load  # noqa: E402

NUMERIC = ["tenure_months", "age", "monthly_spend_k", "orders_last_90d", "days_since_last_order",
           "support_tickets", "avg_rating_given", "app_sessions_30d", "uses_voucher"]
CATEGORICAL = ["city", "plan", "payment_method"]
FEATURES = NUMERIC + CATEGORICAL
TARGET = "churned"
CV = StratifiedKFold(5, shuffle=True, random_state=0)


def candidates():
    return {"logreg": LogisticRegression(max_iter=2000),
            "tree": DecisionTreeClassifier(max_depth=5, random_state=0),
            "forest": RandomForestClassifier(300, min_samples_leaf=3, random_state=0),
            "boosting": HistGradientBoostingClassifier(max_iter=150, learning_rate=0.05, random_state=0)}


def make_pipeline_for(model):
    """Pipeline([("prep", ColumnTransformer(num: median imputer + scaler, cat: one hot ignore unknown)), ("model", model)])"""
    # TODO
    raise NotImplementedError("TODO: implement this")


def compare(train, models):
    """DataFrame indexed by model name with auc_mean and auc_std from cross_val_score(scoring="roc_auc", cv=CV),
    sorted by auc_mean, best first."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def oof_scores(pipe, train):
    """Out of fold P(churn) for every training row: cross_val_predict(..., cv=CV, method="predict_proba")[:, 1]."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def threshold_for_recall(y, scores, target=0.7):
    """Highest threshold whose recall is at least target (float)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def test_report(pipe, train, test, threshold):
    """Fit pipe on train; on test return {"auc", "precision", "recall"} (floats) and "flagged" (int, rows at
    or above the threshold)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def campaign_value(y, flagged, voucher_cost=100, value_saved=600, save_rate=0.4):
    """Net value (float, thousand VND): save_rate * value_saved * (flagged true churners) - voucher_cost * (flagged)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def write_report(path, results):
    """Write a Markdown report and return its text. results keys: table (the compare DataFrame), best,
    threshold, test (dict from test_report), value (campaign value), n_test.

    Template:
        # Churn Model Report
        ## Model comparison (5 fold CV ROC AUC)
        <one line per model: "- name: 0.812 ± 0.010">
        ## Chosen model
        - Model: {best}
        - Threshold: {threshold:.3f} (chosen for 70% recall on out of fold training predictions)
        ## Test set ({n_test} customers)
        - ROC AUC: {auc:.3f}
        - Precision: {precision:.1%}
        - Recall: {recall:.1%}
        - Customers flagged: {flagged}
        - Estimated campaign value: {value:,.0f} thousand VND
    """
    # TODO
    raise NotImplementedError("TODO: implement this")


if __name__ == "__main__":
    df = load("customers_churn")
    train, test = train_test_split(df, test_size=0.25, stratify=df[TARGET], random_state=42)
    table = compare(train, candidates())
    best = table.index[0]
    pipe = make_pipeline_for(candidates()[best])
    t = threshold_for_recall(train[TARGET], oof_scores(pipe, train), 0.7)
    rep = test_report(pipe, train, test, t)
    flagged = pipe.predict_proba(test[FEATURES])[:, 1] >= t
    value = campaign_value(test[TARGET], flagged)
    print(write_report(Path(__file__).with_name("churn_report.md"),
                       {"table": table, "best": best, "threshold": t, "test": rep, "value": value, "n_test": len(test)}))
