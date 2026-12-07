"""Day 09: k nearest neighbours and decision trees for regression.

Fill in every TODO, then run: python -m pytest -v
"""
import sys
from pathlib import Path

from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsRegressor
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeRegressor, export_text

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))  # find mldata.py when run directly
from mldata import houses_clean  # noqa: E402

FEATURES = ["area_m2", "bedrooms", "bathrooms", "floor", "building_age", "distance_center_km", "has_balcony"]
TARGET = "price_billion"


def xy(df):
    """Numeric features with missing values filled by the median, and the target (already done)."""
    X = df[FEATURES].fillna(df[FEATURES].median())
    return X, df[TARGET]


def knn_model(k=10, scale=True):
    """KNeighborsRegressor(n_neighbors=k), preceded by StandardScaler when scale is True."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def scaling_effect(train, test, k=10):
    """(test R² without scaling, test R² with scaling) for knn_model(k)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def tree_model(max_depth=None, min_samples_leaf=1):
    """DecisionTreeRegressor with these settings and random_state=0."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def depth_scores(train, test, depths):
    """(train R² list, test R² list) of tree_model(depth) for each depth."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def tree_rules(tree, feature_names):
    """The fitted tree's rules as text (export_text)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


if __name__ == "__main__":
    train, test = train_test_split(houses_clean(), test_size=0.2, random_state=0)
    print("KNN test R² (raw, scaled):", tuple(round(v, 3) for v in scaling_effect(train, test)))
    depths = [1, 2, 4, 6, 10, None]
    for d, a, b in zip(depths, *depth_scores(train, test, depths)):
        print(f"depth {str(d):4}: train R² {a:.3f}  test R² {b:.3f}")
    X, y = xy(train)
    print(tree_rules(tree_model(2).fit(X, y), FEATURES))
