"""Day 23: Maximum likelihood estimation and where loss functions come from.

Fill in every TODO, then run: python -m pytest -v
"""
import math

import numpy as np


def normal_log_likelihood(x, mu, sigma):
    """Σ log N(x_i | mu, sigma) as a float."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def normal_mle(x):
    """(mu_hat, sigma_hat) maximising the normal likelihood (sigma with ddof=0), as floats."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def bernoulli_log_likelihood(y, p):
    """Σ [y_i log p_i + (1 - y_i) log(1 - p_i)] where p may be a number or an array (float)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def binary_cross_entropy(y, p):
    """-mean[y log p + (1 - y) log(1 - p)] with p clipped to [1e-12, 1 - 1e-12] (float)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def poisson_log_likelihood(x, lam):
    """Σ [x_i log lam - lam - log(x_i!)] using math.lgamma(x_i + 1) (float)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def grid_search_mle(log_lik, grid):
    """The value in grid with the largest log_lik(value) (float)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def exponential_mle(x):
    """MLE of the rate r of an exponential distribution: 1 / mean (float)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


if __name__ == "__main__":
    rng = np.random.default_rng(23)
    visits = rng.poisson(7.3, 500)                   # website visits per minute
    grid = np.linspace(1, 15, 1401)
    lam = grid_search_mle(lambda l: poisson_log_likelihood(visits, l), grid)
    print(f"Poisson λ: grid search {lam:.2f}, sample mean {visits.mean():.2f}")
    heights = rng.normal(165, 7, 300)
    print("normal MLE (μ, σ):", tuple(round(v, 2) for v in normal_mle(heights)))
    y = np.array([1, 0, 1, 1, 0])
    print("BCE of a good model:", round(binary_cross_entropy(y, [0.9, 0.1, 0.8, 0.7, 0.2]), 3),
          " of a coin flip:", round(binary_cross_entropy(y, 0.5), 3))
