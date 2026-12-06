"""Day 23: Method chaining and .pipe: readable data pipelines. Fill in every TODO, then run: python -m pytest -v"""
import pandas as pd


def only_valid(orders):
    """Orders that are not cancelled (use .loc with a lambda so it works inside a chain)."""
    # TODO: orders.loc[lambda d: ...]
    raise NotImplementedError("TODO: implement this")


def add_month(orders):
    """Add a month column 'YYYY-MM' from order_date (assign)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def add_item_revenue(orders, order_items):
    """Merge each order with the sum of its items' revenue (quantity * unit_price * (1 - discount)) as a column
    item_revenue (left merge on order_id, 0 when there are no items)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def monthly_kpis(orders):
    """Per month: orders (count), customers (nunique) and revenue (sum of item_revenue rounded to 0).
    Indexed by month, sorted."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def build_monthly_report(orders, order_items):
    """ONE chain: orders -> only_valid -> add_month -> add_item_revenue(order_items) -> monthly_kpis,
    using .pipe for every step (e.g. orders.pipe(only_valid).pipe(add_month)...)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def top_months(report, n=3):
    """The n months with the highest revenue, as a list of month strings (chain nlargest + index + tolist)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


if __name__ == "__main__":
    import sys
    from pathlib import Path as _Path
    sys.path.insert(0, str(_Path(__file__).resolve().parents[1]))   # find vinashop.py in the top folder
    from vinashop import load
    r = build_monthly_report(load("orders"), load("order_items"))
    print(r, top_months(r), sep="\n\n")
