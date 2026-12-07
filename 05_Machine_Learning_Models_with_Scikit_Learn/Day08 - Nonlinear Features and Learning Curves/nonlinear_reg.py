"""Day 08: Polynomial and spline features, validation curves and learning curves.

Fill in every TODO, then run: python -m pytest -v
"""
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import KFold, learning_curve, validation_curve
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import PolynomialFeatures, SplineTransformer, StandardScaler

CV = KFold(5, shuffle=True, random_state=0)


def tea_sales(n=200, seed=8):
    """Daily temperature (°C) as a (n, 1) array and iced tea cups sold: rises with heat, drops when too hot."""
    rng = np.random.default_rng(seed)
    t = rng.uniform(22, 39, n)
    cups = 40 + 18 * (t - 22) - 0.9 * (t - 22) ** 2 + 2.5 * np.sin(t) + rng.normal(0, 8, n)
    return t.reshape(-1, 1), cups


def poly_model(degree):
    """make_pipeline(PolynomialFeatures(degree, include_bias=False), StandardScaler(), LinearRegression())"""
    # TODO
    raise NotImplementedError("TODO: implement this")


def spline_model(n_knots=5):
    """make_pipeline(SplineTransformer(n_knots=n_knots, degree=3), LinearRegression())"""
    # TODO
    raise NotImplementedError("TODO: implement this")


def degree_curve(X, y, degrees):
    """(train_mean, val_mean) arrays: mean R² over the CV folds for each degree, using validation_curve
    on poly_model(1) with param_name="polynomialfeatures__degree" and cv=CV."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def best_degree(X, y, degrees):
    """The degree (int) with the highest mean validation R²."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def learning_curve_scores(model, X, y, sizes):
    """(train_sizes_abs, train_mean, val_mean) from learning_curve(model, X, y, train_sizes=sizes, cv=CV)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


if __name__ == "__main__":
    X, y = tea_sales()
    degrees = [1, 2, 3, 5, 10, 15]
    tr, va = degree_curve(X, y, degrees)
    for d, a, b in zip(degrees, tr, va):
        print(f"degree {d:2}: train R² {a:.3f}  validation R² {b:.3f}")
    print("best degree:", best_degree(X, y, degrees))
