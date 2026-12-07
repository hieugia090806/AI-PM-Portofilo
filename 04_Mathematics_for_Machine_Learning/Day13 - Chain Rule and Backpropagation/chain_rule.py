"""Day 13: The chain rule, a computational graph by hand and a neuron that learns OR.

Fill in every TODO, then run: python -m pytest -v
"""
import numpy as np

OR_X = np.array([[0, 0], [0, 1], [1, 0], [1, 1]], dtype=float)
OR_Y = np.array([0, 1, 1, 1], dtype=float)


def sigmoid(z):
    """1 / (1 + e^(-z)), works on numbers and arrays."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def sigmoid_derivative(z):
    """σ(z) (1 - σ(z))"""
    # TODO
    raise NotImplementedError("TODO: implement this")


def chain_derivative(f_prime, g, g_prime, x):
    """Derivative of f(g(x)) at x: f'(g(x)) * g'(x)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def graph_forward_backward(x, y, z):
    """f = (x*y + z)**2. Return (f, {"x": df/dx, "y": df/dy, "z": df/dz}) computed with the chain rule."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def neuron_forward(x, w, b):
    """Return (z, a) with z = w · x + b and a = sigmoid(z)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def neuron_backward(x, w, b, y):
    """For one example with loss L = (a - y)²: return (L, dL/dw, dL/db) using the chain rule."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def train_neuron(X, Y, lr=1.0, epochs=2000):
    """Batch gradient descent from w = zeros, b = 0, using the average gradient over all examples.
    Return (w, b)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


if __name__ == "__main__":
    print("f and gradients at (2, -3, 4):", graph_forward_backward(2.0, -3.0, 4.0))
    w, b = train_neuron(OR_X, OR_Y)
    for x in OR_X:
        print(x.astype(int), "->", round(neuron_forward(x, w, b)[1], 3))
