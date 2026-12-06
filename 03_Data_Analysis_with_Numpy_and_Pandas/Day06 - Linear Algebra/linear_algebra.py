"""Day 06: Linear algebra. Build a delivery time model with the normal equation.

X is a (n_samples, n_features) matrix, y a (n_samples,) vector. Fill in every TODO, then run: python -m pytest -v
"""
import numpy as np


def add_bias(X):
    """Prepend a column of ones to X (for the intercept): shape (n, features + 1)."""
    # TODO: np.column_stack([np.ones(len(X)), X])
    raise NotImplementedError("TODO: implement this")


def fit_linear_regression(X, y):
    """Return the weights w (intercept first) minimising squared error, using the normal equation:
    (Xb.T @ Xb) w = Xb.T @ y  where Xb = add_bias(X). Solve it with np.linalg.solve (never inv!)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def predict(X, w):
    """Predictions add_bias(X) @ w."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def mse(y_true, y_pred):
    """Mean squared error as a Python float."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def r2_score(y_true, y_pred):
    """R² = 1 - SS_res / SS_tot as a Python float."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def solve_bundle_prices(bundles, totals):
    """Each row of `bundles` says how many of each product a bundle contains; `totals` are the bundle prices.
    Find the price of each product (a square linear system) with np.linalg.solve."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def cosine_similarity_matrix(M):
    """Cosine similarity between every pair of rows of M: shape (n, n).

    Normalise each row to length 1 (np.linalg.norm with axis=1, keepdims=True), then multiply by its transpose.
    """
    # TODO
    raise NotImplementedError("TODO: implement this")


def most_similar(M, i):
    """Index of the row most similar to row i (excluding i itself), using cosine_similarity_matrix."""
    # TODO
    raise NotImplementedError("TODO: implement this")


if __name__ == "__main__":
    rng = np.random.default_rng(6)
    distance = rng.uniform(1, 20, 200)
    items = rng.integers(1, 6, 200)
    minutes = 12 + 2.5 * distance + 3 * items + rng.normal(0, 4, 200)
    X = np.column_stack([distance, items])
    w = fit_linear_regression(X, minutes)
    print("weights:", w.round(2), "R2:", round(r2_score(minutes, predict(X, w)), 3))
