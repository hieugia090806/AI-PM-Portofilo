"""Day 17: Reshaping: pivot, melt, crosstab, stack. Fill in every TODO, then run: python -m pytest -v"""
import pandas as pd


def monthly_channel_pivot(orders):
    """Rows = month ('YYYY-MM'), columns = channel, values = number of orders, 0 when none.
    Use pivot_table with aggfunc='count' on order_id (add a month column first)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def pivot_to_long(pivot):
    """Turn the monthly_channel_pivot result back into long format with columns month, channel, orders,
    sorted by month then channel (reset_index + melt)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def status_by_channel_pct(orders):
    """Share of each status within each channel (rows sum to 100), rounded to 1: pd.crosstab(..., normalize='index')."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def region_method_revenue(payments, orders, customers, cities):
    """Revenue with regions as rows and payment methods as columns, plus an 'All' row and column for totals
    (pivot_table with margins=True, margins_name='All', aggfunc='sum', fill_value=0)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def wide_scores_to_long(wide):
    """A frame with column student and one column per unit (e.g. COS10009, INF10025) -> long format with columns
    student, unit, score; drop missing scores; sort by student, unit."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def long_scores_to_wide(long):
    """The opposite: student rows, unit columns, score values (pivot). Columns index name should be 'unit'."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def stacked_counts(orders):
    """Number of orders per (channel, status) as a Series with a 2-level index, produced by
    pd.crosstab(channel, status).stack(). Keep only non-zero counts."""
    # TODO
    raise NotImplementedError("TODO: implement this")


if __name__ == "__main__":
    import sys
    from pathlib import Path as _Path
    sys.path.insert(0, str(_Path(__file__).resolve().parents[1]))   # find vinashop.py in the top folder
    from vinashop import load
    print(monthly_channel_pivot(load("orders")).tail(), status_by_channel_pct(load("orders")), sep="\n\n")
