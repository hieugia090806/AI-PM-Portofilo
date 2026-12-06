"""Day 27: Evaluating a classification model with NumPy and pandas.

churn_predictions has churn_score (probability), predicted_churn (score >= 0.5) and actual_churn.
Fill in every TODO, then run: python -m pytest -v
"""
import numpy as np
import pandas as pd


def confusion_matrix(y_true, y_pred):
    """2x2 DataFrame: rows actual (index name 'actual') 0, 1; columns predicted (name 'predicted') 0, 1; counts.
    Use pd.crosstab and make sure all four cells exist (reindex with fill 0)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def metrics(y_true, y_pred):
    """{'accuracy', 'precision', 'recall', 'f1'} for the positive class 1, each rounded to 3 (0.0 when undefined)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def threshold_table(y_true, scores, thresholds):
    """DataFrame indexed by threshold with columns precision, recall, f1 (from metrics) when predicting
    1 for score >= threshold."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def best_threshold(y_true, scores, thresholds):
    """The threshold with the highest f1 (the first one if several tie)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def roc_points(y_true, scores):
    """ROC curve points for thresholds = every distinct score, from high to low, plus a starting point (0, 0).
    Return a DataFrame with columns fpr and tpr (rounded to 4)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def auc(roc):
    """Area under the ROC curve with the trapezoid rule: sum of (fpr[i] - fpr[i-1]) * (tpr[i] + tpr[i-1]) / 2.
    Rounded to 3."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def calibration_table(y_true, scores, bins=(0, 0.2, 0.4, 0.6, 0.8, 1.0)):
    """Group predictions into score bins (pd.cut, include_lowest=True) and show per bin: customers (count),
    avg_score (mean score) and churn_rate (mean of y_true), both rounded to 3. Only non-empty bins."""
    # TODO
    raise NotImplementedError("TODO: implement this")


if __name__ == "__main__":
    import sys
    from pathlib import Path as _Path
    sys.path.insert(0, str(_Path(__file__).resolve().parents[1]))   # find vinashop.py in the top folder
    from vinashop import load
    p = load("churn_predictions")
    print(confusion_matrix(p.actual_churn, p.predicted_churn), metrics(p.actual_churn, p.predicted_churn), sep="\n")
    print("AUC:", auc(roc_points(p.actual_churn, p.churn_score)))
