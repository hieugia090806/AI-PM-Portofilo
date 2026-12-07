"""Day 07: Ridge, Lasso and Elastic Net on the diabetes dataset.

Fill in every TODO, then run: python -m pytest -v
"""
import numpy as np
from sklearn.datasets import load_diabetes
from sklearn.linear_model import ElasticNet, Lasso, Ridge, RidgeCV
from sklearn.model_selection import cross_val_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler


def load_diabetes_xy():
    """(X, y) with X a DataFrame of the 10 features and y a Series, from load_diabetes(as_frame=True)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def ridge_path(X, y, alphas):
    """(len(alphas), n_features) array: coefficients of make_pipeline(StandardScaler(), Ridge(alpha)) per alpha."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def lasso_nonzero(X, y, alphas):
    """List with the number of non zero coefficients of a scaled Lasso(alpha, max_iter=10_000) per alpha."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def lasso_selected(X, y, alpha):
    """Names (list, in column order) of the features with a non zero coefficient in a scaled Lasso."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def best_ridge_alpha(X, y, alphas):
    """alpha_ chosen by make_pipeline(StandardScaler(), RidgeCV(alphas=alphas)) (float)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def cv_r2(model, X, y, cv=5):
    """Mean cross validated R² of make_pipeline(StandardScaler(), model) (float)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


if __name__ == "__main__":
    X, y = load_diabetes_xy()
    alphas = [0.01, 0.1, 1, 5, 10, 20, 40]
    print("lasso non zero weights:", dict(zip(alphas, lasso_nonzero(X, y, alphas))))
    print("features kept at alpha=10:", lasso_selected(X, y, 10))
    print("best ridge alpha:", best_ridge_alpha(X, y, np.logspace(-3, 3, 25)))
    for name, model in [("ridge", Ridge(1.0)), ("lasso", Lasso(1.0)), ("elastic net", ElasticNet(0.5, l1_ratio=0.5))]:
        print(f"{name:12} CV R² {cv_r2(model, X, y):.3f}")
