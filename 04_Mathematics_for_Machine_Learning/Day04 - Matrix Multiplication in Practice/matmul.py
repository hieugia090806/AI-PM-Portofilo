"""Day 04: Matrix multiplication by hand, a dense layer and a weather Markov chain.

Fill in every TODO, then run: python -m pytest -v
"""
import numpy as np

STATES = ["sunny", "cloudy", "rainy"]
# WEATHER[i, j] = probability that tomorrow is state j when today is state i
WEATHER = np.array([
    [0.6, 0.3, 0.1],
    [0.3, 0.4, 0.3],
    [0.2, 0.3, 0.5],
])


def matmul_loops(A, B):
    """Matrix product with three nested Python loops. Raise ValueError if the inner sizes differ.
    Do NOT use @ or np.dot."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def multiplication_count(shape_a, shape_b):
    """Number of scalar multiplications needed for an (n, k) @ (k, m) product (an int)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def dense_layer(X, W, b):
    """Output of a dense neural network layer (before the activation): X @ W + b."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def is_stochastic(P):
    """True if P is square, has no negative entries and every row sums to 1."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def step(p, P):
    """Probabilities tomorrow given today's probability row vector p."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def after_n_steps(p0, P, n):
    """Probabilities after n days (use np.linalg.matrix_power)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def stationary_distribution(P):
    """Long run probabilities π with π @ P = π and sum(π) = 1, from the eigenvector of P.T for eigenvalue 1."""
    # TODO
    raise NotImplementedError("TODO: implement this")


if __name__ == "__main__":
    today = np.array([1.0, 0, 0])
    for n in (1, 2, 7, 30):
        print(f"after {n:2} days:", dict(zip(STATES, after_n_steps(today, WEATHER, n).round(3).tolist())))
    print("stationary:", dict(zip(STATES, stationary_distribution(WEATHER).round(3).tolist())))
