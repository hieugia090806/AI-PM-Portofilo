"""Day 16: Taylor series, local approximations and Newton's method for minimisation.

Fill in every TODO, then run: python -m pytest -v
"""
import math

import numpy as np


def _d1(f, x, h=1e-5):
    return (f(x + h) - f(x - h)) / (2 * h)


def _d2(f, x, h=1e-4):
    return (f(x + h) - 2 * f(x) + f(x - h)) / h ** 2


def exp_taylor(x, n_terms):
    """Σ_{k=0}^{n_terms-1} x^k / k!"""
    # TODO
    raise NotImplementedError("TODO: implement this")


def sin_taylor(x, n_terms):
    """x - x³/3! + x⁵/5! - ... using n_terms non zero terms."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def terms_needed(series, exact, x, tol=1e-8, max_terms=200):
    """Smallest n_terms such that |series(x, n_terms) - exact(x)| < tol."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def linear_approx(f, a, x):
    """f(a) + f'(a)(x - a)"""
    # TODO
    raise NotImplementedError("TODO: implement this")


def quadratic_approx(f, a, x):
    """f(a) + f'(a)(x - a) + ½ f''(a)(x - a)²"""
    # TODO
    raise NotImplementedError("TODO: implement this")


def newton_minimize(f, x0, tol=1e-8, max_iter=100):
    """Repeat x <- x - f'(x) / f''(x) until |step| < tol. Return (x, steps) with steps an int."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def gd_minimize(f, x0, lr=0.1, tol=1e-8, max_iter=100_000):
    """Repeat x <- x - lr f'(x) until |step| < tol. Return (x, steps)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


if __name__ == "__main__":
    for x in (1.0, 5.0, 10.0):
        print(f"e^{x:<4} needs {terms_needed(exp_taylor, math.exp, x, 1e-8 * math.exp(x))} terms")
    loss = lambda w: (w - 3) ** 2 + 0.5 * np.cos(w)       # a bumpy 1D loss
    print("newton:", newton_minimize(loss, 2.0))
    print("gradient descent:", gd_minimize(loss, 2.0, lr=0.05))
