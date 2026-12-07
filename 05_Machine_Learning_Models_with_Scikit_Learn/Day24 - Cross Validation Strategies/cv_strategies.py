"""Day 24: KFold, StratifiedKFold, GroupKFold, TimeSeriesSplit and the feature selection leakage trap.

Fill in every TODO, then run: python -m pytest -v
"""
import sys
from pathlib import Path

import numpy as np
from sklearn.compose import ColumnTransformer
from sklearn.feature_selection import SelectKBest, f_classif
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression, Ridge
from sklearn.model_selection import GroupKFold, KFold, StratifiedKFold, TimeSeriesSplit, cross_val_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))  # find mldata.py when run directly
from mldata import houses_clean  # noqa: E402

NUMERIC = ["area_m2", "bedrooms", "bathrooms", "floor", "building_age", "distance_center_km", "has_balcony"]
CATEGORICAL = ["district", "furnished", "legal_status"]


def price_pipeline():
    """Ridge on log price with the usual preprocessing (already done)."""
    pre = ColumnTransformer([("num", make_pipeline(SimpleImputer(strategy="median"), StandardScaler()), NUMERIC),
                             ("cat", OneHotEncoder(handle_unknown="ignore"), CATEGORICAL)])
    return make_pipeline(pre, Ridge(1.0))


def noise_data(n=100, p=2000, seed=24):
    """Pure noise: random features and random labels. True accuracy of any model is 50% (already done)."""
    rng = np.random.default_rng(seed)
    return rng.normal(size=(n, p)), rng.integers(0, 2, n)


def fold_positive_rates(y, splitter):
    """List with the share of positives (mean of y) in each validation fold of splitter.split(X, y)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def random_vs_group(df):
    """(mean R² with KFold(5, shuffle=True, random_state=0), mean R² with GroupKFold(5) and
    groups=df["district"]) for price_pipeline() predicting np.log(price_billion) from NUMERIC + CATEGORICAL."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def time_folds(n, n_splits=4):
    """[(last training index, first validation index), ...] for TimeSeriesSplit(n_splits) on n rows."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def leaky_selection_accuracy(X, y, k=20):
    """WRONG way: SelectKBest(f_classif, k) fitted on ALL rows, then mean accuracy of
    cross_val_score(LogisticRegression(max_iter=1000), selected X, y, cv=StratifiedKFold(5, shuffle=True, random_state=0))."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def honest_selection_accuracy(X, y, k=20):
    """RIGHT way: the same SelectKBest and LogisticRegression inside make_pipeline, same CV."""
    # TODO
    raise NotImplementedError("TODO: implement this")


if __name__ == "__main__":
    y = np.r_[np.ones(20), np.zeros(80)]
    print("positive share per fold, KFold:          ", np.round(fold_positive_rates(y, KFold(5)), 2).tolist())
    print("positive share per fold, StratifiedKFold:", np.round(fold_positive_rates(y, StratifiedKFold(5)), 2).tolist())
    print("R² random folds vs unseen districts:", tuple(round(v, 3) for v in random_vs_group(houses_clean())))
    print("time folds:", time_folds(100))
    X, y = noise_data()
    print(f"pure noise: leaky CV accuracy {leaky_selection_accuracy(X, y):.2f}, honest {honest_selection_accuracy(X, y):.2f}")
