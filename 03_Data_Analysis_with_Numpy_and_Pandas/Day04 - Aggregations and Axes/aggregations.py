"""Day 04: Aggregations and axes. sales is a (stores, months) array of revenue in millions of VND.

Fill in every TODO, then run: python -m pytest -v
"""
import numpy as np


def total_per_store(sales):
    """Sum of each row: shape (stores,)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def total_per_month(sales):
    """Sum of each column: shape (months,)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def best_month_per_store(sales):
    """Index of the highest month for each store."""
    # TODO: argmax with the right axis
    raise NotImplementedError("TODO: implement this")


def stores_above_average(sales):
    """Indices of stores whose total is above the average store total (np.flatnonzero)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def running_total(sales):
    """Cumulative revenue month by month for each store (same shape as sales)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def month_over_month_pct(sales):
    """Growth in % from each month to the next for each store: shape (stores, months - 1), 1 decimal.

    growth = (this month - previous month) / previous month * 100
    """
    # TODO: np.diff(sales, axis=1) / sales[:, :-1]
    raise NotImplementedError("TODO: implement this")


def summary(sales):
    """Dict with min, max, mean, std (population std, ddof=0) and median of ALL values, each rounded to 2 decimals."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def top_k_stores(sales, k):
    """Indices of the k stores with the highest totals, best first (np.argsort)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def share_of_company(sales):
    """Each store's share of total company revenue in %, 1 decimal: shape (stores,)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


if __name__ == "__main__":
    rng = np.random.default_rng(4)
    s = rng.integers(200, 900, size=(5, 12)).astype(float)
    print(total_per_store(s), best_month_per_store(s), summary(s), sep="\n")
