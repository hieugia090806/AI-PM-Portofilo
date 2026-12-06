"""Day 20: Window-style operations per group (the pandas version of SQL window functions).

Fill in every TODO, then run: python -m pytest -v
"""
import pandas as pd


def order_sequence(orders):
    """Orders sorted by customer_id, order_date, order_id with a new column order_seq: 1 for each customer's
    first order, 2 for the second... (groupby + cumcount). Fresh 0..n-1 index."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def days_since_previous(orders):
    """Same sorting as order_sequence, with days_since_prev = days since the same customer's previous order
    (groupby + diff), NaN for the first order. Fresh index."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def price_rank_in_category(products):
    """New column price_rank: dense rank of price within category_id, 1 = most expensive (groupby + rank).
    Keep the original row order; price_rank as int."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def top_n_per_category(products, n=2):
    """The n most expensive products of each category: columns category_id, name, price, sorted by
    category_id then price descending (ties by product_id). Fresh index. Use sort_values + groupby().head(n)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def running_spend(payments, orders, customer_id):
    """For one customer: payments sorted by paid_at (then payment_id) with columns payment_id, paid_at, amount,
    running_total (cumsum). Fresh index."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def first_orders(orders):
    """Each customer's first order (earliest order_date, ties by order_id): columns customer_id, order_id,
    order_date, sorted by customer_id. Fresh index. Hint: sort, then drop_duplicates('customer_id')."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def spend_quartile(payments, orders):
    """Total spend per customer (index customer_id) and quartile 1..4 like SQL NTILE(4) where 1 = top spenders:
    rank spend descending with method='first' (ties by customer_id), then pd.qcut(rank, 4, labels=[1, 2, 3, 4]).
    Return a DataFrame with columns total_spent and quartile (int), sorted by total_spent descending."""
    # TODO
    raise NotImplementedError("TODO: implement this")


if __name__ == "__main__":
    import sys
    from pathlib import Path as _Path
    sys.path.insert(0, str(_Path(__file__).resolve().parents[1]))   # find vinashop.py in the top folder
    from vinashop import load
    print(order_sequence(load("orders")).head(8), top_n_per_category(load("products")).head(6), sep="\n\n")
