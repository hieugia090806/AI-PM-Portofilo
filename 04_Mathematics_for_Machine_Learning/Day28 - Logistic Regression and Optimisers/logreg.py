"""Day 28: Logistic regression from scratch with gradient descent, momentum and Adam.

Fill in every TODO, then run: python -m pytest -v
"""
import numpy as np


def student_data(n=400, seed=28):
    """Study hours per week, attendance (%) -> passed the unit (1) or not (0). Features are NOT scaled."""
    rng = np.random.default_rng(seed)
    hours = rng.uniform(0, 40, n)
    attendance = rng.uniform(40, 100, n)
    logit = -9 + 0.18 * hours + 0.07 * attendance
    y = (rng.uniform(size=n) < 1 / (1 + np.exp(-logit))).astype(float)
    return np.column_stack([np.ones(n), hours, attendance]), y        # first column is the bias


def sigmoid(z):
    """Numerically stable 1 / (1 + e^(-z))."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def predict_proba(w, Xb):
    """P(y = 1) for every row."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def log_loss(w, Xb, y):
    """Mean binary cross entropy with probabilities clipped to [1e-12, 1 - 1e-12] (float)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def log_loss_gradient(w, Xb, y):
    """Xbᵀ (p - y) / n"""
    # TODO
    raise NotImplementedError("TODO: implement this")


class GD:
    def __init__(self, lr=0.01):
        self.lr = lr

    def step(self, w, g):
        """Return w - lr g."""
        # TODO
        raise NotImplementedError("TODO: implement this")


class Momentum:
    def __init__(self, lr=0.01, beta=0.9):
        self.lr, self.beta, self.v = lr, beta, None

    def step(self, w, g):
        """v <- beta v + g ; return w - lr v."""
        # TODO
        raise NotImplementedError("TODO: implement this")


class Adam:
    def __init__(self, lr=0.01, beta1=0.9, beta2=0.999, eps=1e-8):
        self.lr, self.beta1, self.beta2, self.eps = lr, beta1, beta2, eps
        self.m = self.v = None
        self.t = 0

    def step(self, w, g):
        """One Adam update with bias correction (see the README)."""
        # TODO
        raise NotImplementedError("TODO: implement this")


def train(Xb, y, optimizer, epochs=1000):
    """Start from zeros; each epoch record log_loss, then w = optimizer.step(w, gradient).
    Return (w, losses as an array)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def accuracy(w, Xb, y, threshold=0.5):
    """Fraction of rows where (probability >= threshold) equals y."""
    # TODO
    raise NotImplementedError("TODO: implement this")


if __name__ == "__main__":
    Xb, y = student_data()
    for name, opt in [("GD", GD(0.0005)), ("Momentum", Momentum(0.0005)), ("Adam", Adam(0.05))]:
        w, losses = train(Xb, y, opt, epochs=3000)
        print(f"{name:9} final loss {losses[-1]:.4f}  accuracy {accuracy(w, Xb, y):.3f}  w {w.round(3)}")
