"""Day 15: GroupBy (split, apply, combine). Fill in every TODO, then run: python -m pytest -v"""
import pandas as pd


def orders_per_channel(orders):
    """Number of orders per channel (groupby + size), sorted by channel name."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def revenue_by_method(payments):
    """Total payment amount per method, largest first."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def category_price_stats(products):
    """One row per category_id with named aggregations:
    products (count of product_id), min_price, max_price, avg_price (mean, rounded to 0)."""
    # TODO: .agg(products=("product_id", "count"), ...)
    raise NotImplementedError("TODO: implement this")


def customer_order_stats(orders):
    """Per customer_id: orders (count), first_order and last_order (min/max order_date), and
    channels (number of different channels used, nunique). Sorted by customer_id."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def line_share_of_order(order_items):
    """New frame with revenue = quantity * unit_price * (1 - discount) and share = this line's revenue as a
    fraction of its whole order's revenue (groupby('order_id')['revenue'].transform('sum')), rounded to 3."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def priciest_per_category(products):
    """For each category, the row of its most expensive product: columns category_id, name, price,
    sorted by category_id. Use groupby(...)['price'].idxmax() and .loc."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def frequent_customers(orders, min_orders=10):
    """All orders of customers who have at least min_orders orders (groupby(...).filter(...))."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def channel_status_table(orders):
    """Counts with channel as rows and status as columns, 0 where none: groupby([...]).size().unstack(fill_value=0)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


if __name__ == "__main__":
    import sys
    from pathlib import Path as _Path
    sys.path.insert(0, str(_Path(__file__).resolve().parents[1]))   # find vinashop.py in the top folder
    from vinashop import load
    print(category_price_stats(load("products")), channel_status_table(load("orders")), sep="\n\n")
