"""Day 20: The binomial, Poisson and normal distributions from their formulas.

Fill in every TODO, then run: python -m pytest -v
"""
import math

import numpy as np


def binomial_pmf(k, n, p):
    """P(X = k) for X ~ Binomial(n, p)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def binomial_tail(k, n, p):
    """P(X >= k) for X ~ Binomial(n, p)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def poisson_pmf(k, lam):
    """P(X = k) for X ~ Poisson(lam)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def normal_pdf(x, mu=0.0, sigma=1.0):
    """Normal density; works on numbers and NumPy arrays."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def normal_cdf(x, mu=0.0, sigma=1.0):
    """P(X <= x) for X ~ Normal(mu, sigma), using math.erf. Float."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def expectation(values, probs):
    """Σ x_i p_i as a float."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def variance(values, probs):
    """Σ (x_i - E[X])² p_i as a float."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def calls_needing_extra_staff(lam, capacity):
    """Probability that more than `capacity` calls arrive in an hour, calls ~ Poisson(lam)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


if __name__ == "__main__":
    print("P(at least 3 defects in 50 phones, p=2%) =", round(binomial_tail(3, 50, 0.02), 4))
    for cap in (4, 6, 8):
        print(f"call centre, λ=4.5/h, capacity {cap}: overload probability {calls_needing_extra_staff(4.5, cap):.3f}")
    print("P(exam score > 80) when scores ~ N(65, 10):", round(1 - normal_cdf(80, 65, 10), 4))
