"""Day 01: The scikit-learn estimator API on the Iris dataset.

Fill in every TODO, then run: python -m pytest -v
"""
import pandas as pd
from sklearn.datasets import load_iris
from sklearn.dummy import DummyClassifier
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier


def load_iris_frame():
    """DataFrame with the 4 measurement columns plus `species` (setosa, versicolor, virginica)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def split(df, test_size=0.25, seed=42):
    """X_train, X_test, y_train, y_test with y = df["species"], stratified on y."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def baseline_accuracy(X_train, X_test, y_train, y_test):
    """Test accuracy of DummyClassifier(strategy="most_frequent") (float)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def fit_knn(X_train, y_train, k=5):
    """A fitted KNeighborsClassifier with n_neighbors=k."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def accuracy_by_k(X_train, X_test, y_train, y_test, ks):
    """{k: test accuracy} for every k in ks."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def predict_flower(model, measurements):
    """Species name (str) predicted for one flower given as {column name: value}."""
    # TODO
    raise NotImplementedError("TODO: implement this")


if __name__ == "__main__":
    df = load_iris_frame()
    X_train, X_test, y_train, y_test = split(df)
    print("baseline accuracy:", round(baseline_accuracy(X_train, X_test, y_train, y_test), 3))
    print("KNN accuracy by k:", accuracy_by_k(X_train, X_test, y_train, y_test, [1, 5, 15, 50]))
    model = fit_knn(X_train, y_train)
    flower = dict(zip(X_train.columns, [5.9, 3.0, 5.1, 1.8]))
    print("a new flower is probably:", predict_flower(model, flower))
