"""Day 26: Regression and classification losses, their gradients and a stable softmax.

Fill in every TODO, then run: python -m pytest -v
"""
import numpy as np

# apartment prices (billion VND) on one street; the last one is a luxury penthouse
PRICES = np.array([2.1, 2.4, 2.2, 2.6, 2.3, 2.5, 2.2, 9.8])


def mse(y, y_hat):
    """Mean squared error (float)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def mae(y, y_hat):
    """Mean absolute error (float)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def huber(y, y_hat, delta=1.0):
    """Mean Huber loss (float)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def mse_gradient(y, y_hat):
    """d MSE / d y_hat for every prediction: 2 (y_hat - y) / n."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def best_constant(y, loss, grid):
    """The value c in grid minimising loss(y, np.full_like(y, c)) (float)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def one_hot(labels, n_classes):
    """(n, n_classes) matrix with a 1 in the column of each label."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def softmax(Z):
    """Row wise softmax of a 2D array of scores, numerically stable."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def cross_entropy(labels, P):
    """-mean(log P[i, labels[i]]) with P clipped below at 1e-12 (float)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def softmax_cross_entropy_gradient(Z, labels):
    """Gradient of cross_entropy(labels, softmax(Z)) with respect to Z: (softmax(Z) - one_hot) / n."""
    # TODO
    raise NotImplementedError("TODO: implement this")


if __name__ == "__main__":
    grid = np.linspace(0, 10, 10001)
    for name, loss in [("MSE", mse), ("MAE", mae), ("Huber", huber)]:
        print(f"{name:5} best constant price: {best_constant(PRICES, loss, grid):.3f} billion VND")
    scores = np.array([[2.0, 1.0, 0.1], [1000.0, 1001.0, 999.0]])
    print("softmax:", softmax(scores).round(3).tolist())
    print("cross entropy if right class is 0 and 1:", round(cross_entropy([0, 1], softmax(scores)), 3))
