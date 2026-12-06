"""Day 03: Vectorisation and broadcasting. No Python loops allowed today!

Fill in every TODO, then run: python -m pytest -v
"""
import numpy as np


def vnd_to_usd(prices_vnd, rate=25_000):
    """Convert an array of VND prices to USD, rounded to 2 decimals."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def apply_discounts(prices, discounts):
    """Element-wise: price * (1 - discount). Both arrays have the same shape."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def price_table(prices, multipliers):
    """Every price times every multiplier: shape (len(prices), len(multipliers)).

    Use broadcasting: prices[:, None] * multipliers[None, :]  (or np.newaxis).
    """
    # TODO
    raise NotImplementedError("TODO: implement this")


def row_shares(m):
    """Divide every row by its own total so each row sums to 1."""
    # TODO: m.sum(axis=1, keepdims=True)
    raise NotImplementedError("TODO: implement this")


def centre_columns(m):
    """Subtract each column's mean from that column (every column then has mean 0)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def distance_matrix(points):
    """Pairwise Euclidean distances between n points of shape (n, 2): result shape (n, n)."""
    # TODO: diff = points[:, None, :] - points[None, :, :]; then sqrt of the summed squares on the last axis
    raise NotImplementedError("TODO: implement this")


def savings_growth(principal, yearly_rate, years):
    """Balance at the end of year 0, 1, ..., years with compound interest: shape (years + 1,), 2 decimals."""
    # TODO: principal * (1 + rate) ** np.arange(years + 1)
    raise NotImplementedError("TODO: implement this")


def safe_divide(a, b):
    """a / b element-wise, but 0.0 wherever b == 0 (no warnings, no inf)."""
    # TODO: np.divide(a, b, out=np.zeros(...), where=b != 0)
    raise NotImplementedError("TODO: implement this")


if __name__ == "__main__":
    prices = np.array([290_000, 1_290_000, 19_990_000])
    print(vnd_to_usd(prices))
    print(price_table(prices, np.array([0.9, 1.0, 1.1])))
