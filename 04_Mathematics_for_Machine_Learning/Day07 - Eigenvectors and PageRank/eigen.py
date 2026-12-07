"""Day 07: Power iteration and PageRank.

Fill in every TODO, then run: python -m pytest -v
"""
import numpy as np

PAGES = ["home", "courses", "ai_unit", "library", "news", "events"]
# (from, to) links between pages of a small university website
LINKS = [(0, 1), (0, 4), (0, 3), (1, 2), (1, 0), (2, 1), (2, 3),
         (3, 0), (4, 0), (4, 5), (5, 4), (5, 2)]


def power_iteration(A, iters=1000, tol=1e-12):
    """Dominant eigenpair of A. Start from a vector of ones, repeat v = A v / ‖A v‖ until the change
    is below tol (or iters steps). Return (eigenvalue as float, unit eigenvector) with the sign chosen
    so the entry with the largest absolute value is positive. Use the Rayleigh quotient for the value."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def rayleigh_quotient(A, v):
    """(vᵀ A v) / (vᵀ v) as a float."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def is_eigenpair(A, lam, v, tol=1e-8):
    """True if A v ≈ lam v (np.allclose with atol=tol) and v is not the zero vector."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def link_matrix(links, n):
    """Column stochastic (n, n) matrix: M[j, i] = 1/outdegree(i) for each link i -> j.
    A page with no outgoing links gets the column 1/n everywhere."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def pagerank(links, n, damping=0.85, tol=1e-12, max_iter=10_000):
    """PageRank scores (sum to 1) using G = damping * M + (1 - damping) / n and power iteration
    from the uniform vector, stopping when the L1 change is below tol."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def ranking(scores, names):
    """Names sorted from highest to lowest score (ties keep the original order)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


if __name__ == "__main__":
    r = pagerank(LINKS, len(PAGES))
    for name, score in zip(ranking(r, PAGES), sorted(r, reverse=True)):
        print(f"{name:10} {score:.3f}")
