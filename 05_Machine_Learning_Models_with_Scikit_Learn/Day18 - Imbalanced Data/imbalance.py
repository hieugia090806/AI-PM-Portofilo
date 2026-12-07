"""Day 18: Fraud detection with a 1.3% positive class: metrics, class weights, oversampling, thresholds.

Fill in every TODO, then run: python -m pytest -v
"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.dummy import DummyClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (accuracy_score, average_precision_score, precision_recall_curve, precision_score,
                             recall_score)
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))  # find mldata.py when run directly
from mldata import load  # noqa: E402


def fraud_xy():
    """(X, y): all columns except transaction_id and is_fraud, with merchant_category one hot encoded
    (pd.get_dummies, dtype=float); y = is_fraud."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def logreg(class_weight=None):
    """Scaled logistic regression (already done)."""
    return make_pipeline(StandardScaler(), LogisticRegression(class_weight=class_weight, max_iter=2000))


def accuracy_trap(X_train, X_test, y_train, y_test):
    """(test accuracy, test recall) of DummyClassifier(strategy="most_frequent")."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def weighted_vs_plain(X_train, X_test, y_train, y_test):
    """{"plain": (precision, recall), "balanced": (precision, recall)} on the test set for logreg(None)
    and logreg("balanced"), using predict (threshold 0.5) and zero_division=0."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def random_oversample(X, y, seed=0):
    """(X_balanced, y_balanced): append minority rows drawn with replacement (rng.choice on the minority
    index, rng = np.random.default_rng(seed)) until both classes have the same count."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def precision_at_k(y, scores, k):
    """Fraction of real positives among the k highest scores (float)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def best_f1_threshold(y, scores):
    """(threshold, F1) with the largest F1 along precision_recall_curve."""
    # TODO
    raise NotImplementedError("TODO: implement this")


if __name__ == "__main__":
    X, y = fraud_xy()
    parts = train_test_split(X, y, test_size=0.3, stratify=y, random_state=0)
    Xtr, Xte, ytr, yte = parts
    print("dummy (accuracy, recall):", accuracy_trap(*parts))
    print("logreg plain vs balanced (precision, recall):", weighted_vs_plain(*parts))
    s = logreg("balanced").fit(Xtr, ytr).predict_proba(Xte)[:, 1]
    print("average precision:", round(average_precision_score(yte, s), 3), " precision@20:", precision_at_k(yte, s, 20))
    print("best F1 threshold:", best_f1_threshold(yte, s))
