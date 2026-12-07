"""Day 11: Numerical derivatives, Newton's method and the best price for a bubble tea shop.

Fill in every TODO, then run: python -m pytest -v
"""
import numpy as np


def forward_difference(f, x, h=1e-5):
    """(f(x + h) - f(x)) / h"""
    # TODO
    raise NotImplementedError("TODO: implement this")


def central_difference(f, x, h=1e-5):
    """(f(x + h) - f(x - h)) / (2 h)"""
    # TODO
    raise NotImplementedError("TODO: implement this")


def error_table(f, df, x, hs):
    """Array of shape (len(hs), 2): absolute error of the forward and central difference at x for each h,
    compared with the exact derivative df(x)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def second_derivative(f, x, h=1e-4):
    """(f(x + h) - 2 f(x) + f(x - h)) / h²"""
    # TODO
    raise NotImplementedError("TODO: implement this")


def tangent_line(f, a):
    """(slope, intercept) of the tangent line of f at a, slope from central_difference. Floats."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def newton_root(f, x0, tol=1e-10, max_iter=100):
    """Find x with f(x) ≈ 0 by Newton's method (derivative from central_difference).
    Stop when |step| < tol and return a float; raise RuntimeError after max_iter steps."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def best_price(cost, a, b):
    """Price p maximising profit(p) = (p - cost) * (a - b p): solve profit'(p) = 0 with newton_root,
    starting halfway between cost and a / b. Return a float."""
    # TODO
    raise NotImplementedError("TODO: implement this")


if __name__ == "__main__":
    print("sqrt(2) by Newton:", newton_root(lambda x: x ** 2 - 2, 1.0))
    hs = [1e-1, 1e-3, 1e-5, 1e-8, 1e-12]
    for h, (fe, ce) in zip(hs, error_table(np.sin, np.cos, 1.0, hs)):
        print(f"h={h:.0e}  forward error {fe:.1e}  central error {ce:.1e}")
    # cost 18k VND per cup; demand = 500 - 10 * price (price in thousand VND)
    print("best bubble tea price (thousand VND):", round(best_price(18, 500, 10), 2))
