"""Day 14: Linear and kernel support vector machines, C and gamma, and why scaling matters.

Fill in every TODO, then run: python -m pytest -v
"""
import numpy as np
from sklearn.datasets import load_breast_cancer, make_moons
from sklearn.model_selection import cross_val_score, train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC, LinearSVC


def moons(n=400, noise=0.25, seed=14):
    """(X, y) from make_moons(n_samples=n, noise=noise, random_state=seed)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def linear_svm(C=1.0):
    """make_pipeline(StandardScaler(), LinearSVC(C=C, max_iter=10_000))"""
    # TODO
    raise NotImplementedError("TODO: implement this")


def rbf_svm(C=1.0, gamma="scale"):
    """make_pipeline(StandardScaler(), SVC(kernel="rbf", C=C, gamma=gamma))"""
    # TODO
    raise NotImplementedError("TODO: implement this")


def grid_accuracy(X, y, Cs, gammas):
    """(len(Cs), len(gammas)) array of mean 5 fold accuracy of rbf_svm(C, gamma)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def n_support_vectors(pipe):
    """Total number of support vectors of a fitted rbf_svm pipeline (int)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def scaling_effect(X_train, X_test, y_train, y_test):
    """(test accuracy of SVC() on raw features, test accuracy of rbf_svm() with scaling)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


if __name__ == "__main__":
    X, y = moons()
    print("linear SVM CV accuracy:", round(cross_val_score(linear_svm(), X, y, cv=5).mean(), 3))
    Cs, gammas = [0.1, 1, 100], [0.1, 1, 50]
    grid = grid_accuracy(X, y, Cs, gammas)
    print("RBF grid (rows C, columns gamma):\n", grid.round(3))
    for g in gammas:
        print(f"gamma={g}: support vectors {n_support_vectors(rbf_svm(1, g).fit(X, y))}")
    data = load_breast_cancer()
    print("cancer raw vs scaled:", scaling_effect(*train_test_split(data.data, data.target, random_state=0)))
