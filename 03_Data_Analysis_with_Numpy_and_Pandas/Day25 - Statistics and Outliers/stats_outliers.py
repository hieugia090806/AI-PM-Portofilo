"""Day 25: Descriptive statistics and outliers. Fill in every TODO, then run: python -m pytest -v"""
import numpy as np
import pandas as pd


def iqr_bounds(s):
    """(low, high) = (Q1 - 1.5 * IQR, Q3 + 1.5 * IQR) using s.quantile, each rounded to 2."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def iqr_outliers(df, column):
    """Rows of df whose column value is outside iqr_bounds."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def zscore_outliers(s, threshold=3.0):
    """Values whose |z-score| > threshold, with z = (x - mean) / std (pandas std, ddof=1)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def winsorize(s, lower=0.05, upper=0.95):
    """Clip values to the given lower and upper quantiles (s.clip(...))."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def skew_before_after_log(s):
    """{'skew': skewness of s, 'skew_log': skewness of np.log1p(s)}, each rounded to 3."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def amount_by_channel(payments, orders):
    """Payment amount statistics per channel: columns count, mean, median, std (all rounded to 0 except count),
    indexed by channel (sorted)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def price_correlations(products):
    """Pearson correlation matrix of price, cost and stock, rounded to 3."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def compare_mean_median(s):
    """{'mean': ..., 'median': ..., 'mean_minus_median': ...} rounded to 0. A big positive gap means right skew."""
    # TODO
    raise NotImplementedError("TODO: implement this")


if __name__ == "__main__":
    import sys
    from pathlib import Path as _Path
    sys.path.insert(0, str(_Path(__file__).resolve().parents[1]))   # find vinashop.py in the top folder
    from vinashop import load
    p = load("payments")
    print(iqr_bounds(p["amount"]), len(iqr_outliers(p, "amount")), skew_before_after_log(p["amount"]))
