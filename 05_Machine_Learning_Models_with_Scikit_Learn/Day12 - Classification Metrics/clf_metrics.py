"""Day 12: Confusion matrices, precision, recall, AUC and choosing a threshold for churn.

Fill in every TODO, then run: python -m pytest -v
"""
import sys
from pathlib import Path

import numpy as np
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (accuracy_score, average_precision_score, confusion_matrix, f1_score,
                             precision_recall_curve, precision_score, recall_score, roc_auc_score)
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))  # find mldata.py when run directly
from mldata import load  # noqa: E402


def churn_scores(seed=0):
    """Fit a simple churn model and return (y_test, scores_test) (already done)."""
    df = load("customers_churn")
    num = ["tenure_months", "age", "monthly_spend_k", "orders_last_90d", "days_since_last_order",
           "support_tickets", "avg_rating_given", "app_sessions_30d", "uses_voucher"]
    cat = ["city", "plan", "payment_method"]
    pre = ColumnTransformer([("num", make_pipeline(SimpleImputer(strategy="median"), StandardScaler()), num),
                             ("cat", OneHotEncoder(handle_unknown="ignore"), cat)])
    model = make_pipeline(pre, LogisticRegression(max_iter=2000))
    tr, te = train_test_split(df, test_size=0.3, stratify=df["churned"], random_state=seed)
    model.fit(tr[num + cat], tr["churned"])
    return te["churned"].to_numpy(), model.predict_proba(te[num + cat])[:, 1]


def confusion_counts(y, pred):
    """{"tn": ..., "fp": ..., "fn": ..., "tp": ...} as ints."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def precision_recall_f1(counts):
    """(precision, recall, f1) computed by hand from the counts; use 0.0 when a denominator is 0."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def metrics_at(y, scores, threshold=0.5):
    """{"precision", "recall", "f1", "accuracy"} for the predictions scores >= threshold (sklearn, zero_division=0)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def threshold_for_recall(y, scores, target=0.7):
    """Highest threshold (from precision_recall_curve) whose recall is >= target (float)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def ranking_scores(y, scores):
    """(ROC AUC, average precision) as floats."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def cheapest_threshold(y, scores, cost_fp, cost_fn, thresholds):
    """(threshold, total cost) minimising cost_fp * FP + cost_fn * FN over the given thresholds."""
    # TODO
    raise NotImplementedError("TODO: implement this")


if __name__ == "__main__":
    y, s = churn_scores()
    print("churn rate in test:", round(y.mean(), 3))
    print("at 0.5:", {k: round(v, 3) for k, v in metrics_at(y, s).items()})
    t = threshold_for_recall(y, s, 0.7)
    print(f"to catch 70% of churners use threshold {t:.3f}:", {k: round(v, 3) for k, v in metrics_at(y, s, t).items()})
    print("ROC AUC, average precision:", tuple(round(v, 3) for v in ranking_scores(y, s)))
    # a voucher costs 100k VND; a lost customer costs 500k VND of margin
    print("cheapest threshold and cost (k VND):", cheapest_threshold(y, s, 100, 500, np.linspace(0.05, 0.95, 19)))
