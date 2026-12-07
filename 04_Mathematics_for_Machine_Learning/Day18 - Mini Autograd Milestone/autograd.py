"""Day 18 (milestone): A tiny automatic differentiation engine and a training loop built on it.

Fill in every TODO, then run: python -m pytest -v
"""
import math


class Value:
    """A number that remembers how it was computed, so gradients can flow backwards."""

    def __init__(self, data, _children=(), _op=""):
        self.data = float(data)
        self.grad = 0.0
        self._backward = lambda: None
        self._prev = set(_children)
        self._op = _op

    def __repr__(self):
        return f"Value(data={self.data:.4f}, grad={self.grad:.4f})"

    # ----- core operations: you write these -----
    def __add__(self, other):
        """self + other (other may be a plain number)."""
        other = other if isinstance(other, Value) else Value(other)
        # TODO: create out, define _backward, attach it, return out
        raise NotImplementedError("TODO: implement this")

    def __mul__(self, other):
        """self * other (other may be a plain number)."""
        other = other if isinstance(other, Value) else Value(other)
        # TODO
        raise NotImplementedError("TODO: implement this")

    def __pow__(self, k):
        """self ** k for a plain int or float k."""
        assert isinstance(k, (int, float)), "only number powers are supported"
        # TODO
        raise NotImplementedError("TODO: implement this")

    def exp(self):
        """e ** self"""
        # TODO
        raise NotImplementedError("TODO: implement this")

    def tanh(self):
        """tanh(self)"""
        # TODO
        raise NotImplementedError("TODO: implement this")

    def relu(self):
        """max(0, self)"""
        # TODO
        raise NotImplementedError("TODO: implement this")

    def backward(self):
        """Fill .grad of every Value this one depends on (topological order, then reversed)."""
        # TODO
        raise NotImplementedError("TODO: implement this")

    # ----- built on top of yours (already done) -----
    def __neg__(self):
        return self * -1

    def __sub__(self, other):
        return self + (-other)

    def __rsub__(self, other):
        return other + (-self)

    def __radd__(self, other):
        return self + other

    def __rmul__(self, other):
        return self * other

    def __truediv__(self, other):
        return self * (other if isinstance(other, Value) else Value(other)) ** -1

    def __rtruediv__(self, other):
        return Value(other) * self ** -1


def neuron(xs, ws, b):
    """tanh(Σ w_i x_i + b) where every argument may be a Value or a number. Return a Value."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def fit_line(xs, ys, lr=0.01, epochs=500):
    """Fit y = w x + b by gradient descent on the mean squared error, using Value for the gradients.
    Start from w = 0, b = 0. Return (w, b) as floats."""
    # TODO
    raise NotImplementedError("TODO: implement this")


if __name__ == "__main__":
    a, b = Value(2.0), Value(-3.0)
    c = a * b + a ** 2
    c.backward()
    print("c =", c.data, "dc/da =", a.grad, "dc/db =", b.grad)
    xs = [0, 1, 2, 3, 4, 5]
    ys = [1.1, 2.9, 5.2, 7.1, 8.8, 11.2]           # roughly y = 2x + 1
    print("fitted (w, b):", tuple(round(v, 3) for v in fit_line(xs, ys, lr=0.02, epochs=2000)))
