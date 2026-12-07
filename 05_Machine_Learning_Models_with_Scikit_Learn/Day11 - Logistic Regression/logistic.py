"""Day 11: Logistic regression on the breast cancer dataset: probabilities, thresholds, coefficients.

Fill in every TODO, then run: python -m pytest -v
"""
import numpy as np
import pandas as pd
from sklearn.datasets import load_breast_cancer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler


def load_cancer():
    """(X DataFrame of 30 features, y Series) with y = 1 for malignant and 0 for benign."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def logistic_pipeline(C=1.0):
    """make_pipeline(StandardScaler(), LogisticRegression(C=C, max_iter=5000))"""
    # TODO
    raise NotImplementedError("TODO: implement this")


def predict_with_threshold(proba, threshold=0.5):
    """Integer array: 1 where proba >= threshold, else 0."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def top_coefficients(pipe, k=5):
    """Series of the k coefficients with the largest absolute value (keep their sign), indexed by
    feature name, ordered by absolute value (largest first)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def c_sweep(X_train, X_test, y_train, y_test, Cs):
    """{C: test accuracy} for logistic_pipeline(C)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def odds_ratios(pipe):
    """Series exp(coef) indexed by feature name (odds multiplier per +1 standard deviation)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


if __name__ == "__main__":
    X, y = load_cancer()
    Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.25, stratify=y, random_state=0)
    pipe = logistic_pipeline().fit(Xtr, ytr)
    proba = pipe.predict_proba(Xte)[:, 1]
    for t in (0.5, 0.2):
        pred = predict_with_threshold(proba, t)
        missed = int(((pred == 0) & (yte == 1)).sum())
        alarms = int(((pred == 1) & (yte == 0)).sum())
        print(f"threshold {t}: missed cancers {missed}, false alarms {alarms}")
    print("strongest features:\n", top_coefficients(pipe).round(2))
    print("accuracy by C:", {k: round(v, 3) for k, v in c_sweep(Xtr, Xte, ytr, yte, [0.001, 0.01, 1, 100]).items()})
