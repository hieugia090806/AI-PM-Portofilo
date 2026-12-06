"""Day 29: SQL and pandas together with sqlite3. Fill in every TODO, then run: python -m pytest -v"""
import sqlite3

import pandas as pd


def load_tables(conn, tables):
    """Write each DataFrame of the dict {name: df} into the database with df.to_sql(name, conn, index=False,
    if_exists='replace'). Return the sorted list of table names now in the database (from sqlite_master)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def query(conn, sql, params=None):
    """Run a SELECT and return a DataFrame (pd.read_sql_query with params)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def revenue_by_channel_sql(conn):
    """SQL version: channel and revenue (sum of payments.amount) joined from payments and orders,
    ordered by revenue descending. Return the DataFrame from query()."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def revenue_by_channel_pandas(orders, payments):
    """The same answer in pandas, with the same columns (channel, revenue) and a fresh 0..n-1 index."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def orders_of_customer(conn, customer_id):
    """All orders of one customer (order_id, order_date, status) ordered by order_date, order_id,
    using a ? placeholder (never an f-string!)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def save_summary(conn, summary, table_name):
    """Save a DataFrame as a table (replace if it exists) and return the number of rows in that table (COUNT(*))."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def heavy_sql_light_pandas(conn):
    """Let SQL aggregate (customer_id, total_spent per customer from payments + orders), then use pandas to add
    spend_quartile with pd.qcut(total_spent.rank(method='first', ascending=False), 4, labels=[1, 2, 3, 4]) as int.
    Sorted by total_spent descending, fresh index."""
    # TODO
    raise NotImplementedError("TODO: implement this")


if __name__ == "__main__":
    import sys
    from pathlib import Path as _Path
    sys.path.insert(0, str(_Path(__file__).resolve().parents[1]))   # find vinashop.py in the top folder
    from vinashop import TABLES, load
    conn = sqlite3.connect(":memory:")
    print(load_tables(conn, {t: load(t) for t in TABLES}))
    print(revenue_by_channel_sql(conn))
