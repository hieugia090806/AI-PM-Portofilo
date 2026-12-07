"""Day 30 (capstone): A two layer neural network trained from scratch on spiral data.

Fill in every TODO, then run: python -m pytest -v   and   python neural_net.py
"""
from pathlib import Path

import numpy as np


def make_spirals(n_per_class=100, n_classes=3, seed=30):
    """The classic spiral dataset: X has shape (n_per_class * n_classes, 2), y holds class ids."""
    rng = np.random.default_rng(seed)
    X = np.zeros((n_per_class * n_classes, 2))
    y = np.zeros(n_per_class * n_classes, dtype=int)
    for c in range(n_classes):
        idx = range(n_per_class * c, n_per_class * (c + 1))
        r = np.linspace(0.0, 1, n_per_class)
        t = np.linspace(c * 4, (c + 1) * 4, n_per_class) + rng.normal(0, 0.2, n_per_class)
        X[idx] = np.column_stack([r * np.sin(t), r * np.cos(t)])
        y[idx] = c
    return X, y


def softmax(S):
    E = np.exp(S - S.max(axis=1, keepdims=True))
    return E / E.sum(axis=1, keepdims=True)


def accuracy(pred, y):
    return float(np.mean(np.asarray(pred) == np.asarray(y)))


class TwoLayerNet:
    """input -> dense -> ReLU -> dense -> softmax"""

    def __init__(self, n_in, n_hidden, n_out, seed=0):
        """He initialisation: W ~ Normal(0, sqrt(2 / fan_in)) drawn with rng = np.random.default_rng(seed),
        W1 first then W2; biases are zeros. Store everything in self.params."""
        # TODO
        raise NotImplementedError("TODO: implement this")

    def forward(self, X):
        """Return (scores, cache). scores = ReLU(X W1 + b1) W2 + b2."""
        # TODO
        raise NotImplementedError("TODO: implement this")

    def loss_and_grads(self, X, y, reg=1e-3):
        """Mean cross entropy + 0.5 reg (‖W1‖² + ‖W2‖²), and the gradient of every parameter."""
        # TODO
        raise NotImplementedError("TODO: implement this")

    def predict(self, X):
        """Class with the highest score for each row."""
        # TODO
        raise NotImplementedError("TODO: implement this")


def train(net, X, y, lr=1.0, epochs=3000, reg=1e-3):
    """Full batch gradient descent on net.params (update in place). Return the list of losses
    (the loss computed at each epoch before its update)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def gradient_check(net, X, y, reg=1e-3, h=1e-6):
    """Largest relative error |a - n| / max(|a| + |n|, 1e-12) over every entry of every parameter,
    comparing loss_and_grads with central differences of the loss."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def softmax_regression(X, y, lr=1.0, epochs=3000):
    """Linear baseline: scores = X W + b trained with gradient descent on cross entropy from zeros.
    Return its training accuracy (float)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def write_report(path, results):
    """Write a Markdown report to `path` and return the text. `results` has the keys
    hidden, epochs, lr, reg, first_loss, final_loss, train_acc, test_acc, baseline_acc, grad_check.

    Template (keep these headings and labels):
        # Spiral Classifier Training Report
        ## Setup
        - Hidden units: {hidden}
        - Epochs: {epochs}
        - Learning rate: {lr}
        - L2 strength: {reg}
        ## Results
        | Metric | Value |
        |---|---|
        | Loss (first epoch) | {first_loss:.4f} |
        | Loss (last epoch) | {final_loss:.4f} |
        | Train accuracy | {train_acc:.1%} |
        | Test accuracy | {test_acc:.1%} |
        | Linear baseline accuracy | {baseline_acc:.1%} |
        | Gradient check (max relative error) | {grad_check:.1e} |
        ## Conclusion
        one sentence comparing the network with the linear baseline
    """
    # TODO
    raise NotImplementedError("TODO: implement this")


if __name__ == "__main__":
    X, y = make_spirals(seed=30)
    X_test, y_test = make_spirals(seed=31)
    check = gradient_check(TwoLayerNet(2, 10, 3, seed=1), X[::10], y[::10])
    net = TwoLayerNet(2, 100, 3, seed=0)
    hist = train(net, X, y, lr=1.0, epochs=3000, reg=1e-3)
    results = dict(hidden=100, epochs=3000, lr=1.0, reg=1e-3, first_loss=hist[0], final_loss=hist[-1],
                   train_acc=accuracy(net.predict(X), y), test_acc=accuracy(net.predict(X_test), y_test),
                   baseline_acc=softmax_regression(X, y), grad_check=check)
    print(write_report(Path(__file__).with_name("training_report.md"), results))
