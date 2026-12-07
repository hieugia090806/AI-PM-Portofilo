"""Day 22: PCA on handwritten digits: variance, compression and PCA inside a classifier pipeline.

Fill in every TODO, then run: python -m pytest -v
"""
import numpy as np
from sklearn.datasets import load_digits
from sklearn.decomposition import PCA
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler


def numpy_variance_ratio(X):
    """Explained variance ratio of every component, largest first, from the eigenvalues of the
    covariance matrix of X (np.linalg.eigvalsh). Your maths Day 10 approach."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def components_for(X, target=0.95):
    """Number of components PCA(n_components=target) keeps (int)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def reconstruction_error(X, k):
    """Mean squared error between X and pca.inverse_transform(pca.transform(X)) for PCA(k, random_state=0)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def pca_classifier(k):
    """make_pipeline(StandardScaler(), PCA(n_components=k, random_state=0), LogisticRegression(max_iter=5000))"""
    # TODO
    raise NotImplementedError("TODO: implement this")


def accuracy_by_components(X_train, X_test, y_train, y_test, ks):
    """{k: test accuracy of pca_classifier(k)}"""
    # TODO
    raise NotImplementedError("TODO: implement this")


if __name__ == "__main__":
    X, y = load_digits(return_X_y=True)
    print("components for 90 / 95 / 99% variance:", [components_for(X, t) for t in (0.9, 0.95, 0.99)])
    print("reconstruction MSE for k = 5, 15, 40:", [round(reconstruction_error(X, k), 2) for k in (5, 15, 40)])
    parts = train_test_split(X, y, test_size=0.25, stratify=y, random_state=0)
    print("accuracy by components:", {k: round(v, 3) for k, v in accuracy_by_components(*parts, [2, 5, 10, 20, 40]).items()})
