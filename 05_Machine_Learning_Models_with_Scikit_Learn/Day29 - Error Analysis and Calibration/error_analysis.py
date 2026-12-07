"""Day 29: Slicing errors by segment, calibration of probabilities and paired model comparison.

Fill in every TODO, then run: python -m pytest -v
"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.calibration import CalibratedClassifierCV, calibration_curve
from sklearn.compose import ColumnTransformer, TransformedTargetRegressor
from sklearn.ensemble import RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression, Ridge
from sklearn.model_selection import StratifiedKFold, cross_val_score, train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))  # find mldata.py when run directly
from mldata import churn_xy, houses_clean  # noqa: E402

NUMERIC = ["area_m2", "bedrooms", "bathrooms", "floor", "building_age", "distance_center_km", "has_balcony"]
CATEGORICAL = ["district", "furnished", "legal_status"]


def price_predictions():
    """Test listings with their true price_billion and the model's pred column (already done)."""
    df = houses_clean()
    train, test = train_test_split(df, test_size=0.3, random_state=29)
    pre = ColumnTransformer([("num", make_pipeline(SimpleImputer(strategy="median"), StandardScaler()), NUMERIC),
                             ("cat", OneHotEncoder(handle_unknown="ignore"), CATEGORICAL)])
    model = TransformedTargetRegressor(make_pipeline(pre, Ridge(1.0)), func=np.log, inverse_func=np.exp)
    model.fit(train[NUMERIC + CATEGORICAL], train["price_billion"])
    return test.assign(pred=model.predict(test[NUMERIC + CATEGORICAL])).reset_index(drop=True)


def error_by_segment(df, segment):
    """DataFrame indexed by segment value with columns count, mae, mape (from price_billion and pred),
    sorted by mape, worst first."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def worst_predictions(df, k=5):
    """The k rows with the largest absolute percentage error, with an extra column ape, worst first."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def calibration_table(y, p, n_bins=5):
    """DataFrame with columns mean_predicted and fraction_positive from calibration_curve(y, p, n_bins=n_bins)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def brier(y, p):
    """mean((p - y)²) as a float."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def calibrated_forest(X_train, y_train):
    """CalibratedClassifierCV(RandomForestClassifier(200, random_state=0), method="isotonic", cv=5) fitted."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def paired_comparison(model_a, model_b, X, y):
    """Both models scored with cross_val_score(scoring="roc_auc", cv=StratifiedKFold(10, shuffle=True, random_state=0)).
    Return {"mean_diff": mean(a - b), "a_wins": folds where a > b, "n_folds": 10}."""
    # TODO
    raise NotImplementedError("TODO: implement this")


if __name__ == "__main__":
    pred = price_predictions()
    print(error_by_segment(pred, "district").round(3))
    print(worst_predictions(pred, 3)[["district", "area_m2", "price_billion", "pred", "ape"]].round(2))
    X, y = churn_xy()
    Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.3, stratify=y, random_state=0)
    raw = RandomForestClassifier(200, random_state=0).fit(Xtr, ytr).predict_proba(Xte)[:, 1]
    cal = calibrated_forest(Xtr, ytr).predict_proba(Xte)[:, 1]
    print(f"Brier score: raw forest {brier(yte, raw):.4f}, calibrated {brier(yte, cal):.4f}")
    lin = make_pipeline(StandardScaler(), LogisticRegression(max_iter=2000))
    print("logreg vs forest:", paired_comparison(lin, RandomForestClassifier(200, min_samples_leaf=3, random_state=0), X, y))
