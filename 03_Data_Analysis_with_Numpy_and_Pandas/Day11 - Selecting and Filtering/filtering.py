"""Day 11: Selecting and filtering rows and columns. Fill in every TODO, then run: python -m pytest -v"""
import pandas as pd


def expensive_products(products, min_price):
    """Rows of products with price >= min_price, only columns name and price."""
    # TODO: products.loc[mask, ["name", "price"]]
    raise NotImplementedError("TODO: implement this")


def first_rows_cols(df, n_rows, n_cols):
    """The first n_rows rows and first n_cols columns, by POSITION (iloc)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def active_in_categories(products, category_ids):
    """Active products (is_active == 1) whose category_id is in category_ids. All columns."""
    # TODO: & and isin, with brackets
    raise NotImplementedError("TODO: implement this")


def orders_between(orders, start, end):
    """Orders with order_date between start and end (inclusive, strings like '2026-06-01')."""
    # TODO: .between
    raise NotImplementedError("TODO: implement this")


def delivered_store_orders(orders):
    """Store orders that were delivered, written with df.query(...)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def open_orders(orders):
    """Orders whose status is NOT delivered and NOT cancelled (use ~ and isin)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def top_n(products, column, n):
    """The n rows with the largest values of column (nlargest)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def missing_contact(customers):
    """customer_id, email and phone of customers missing an email OR a phone."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def with_new_price(products, product_id, new_price):
    """A COPY of products where one product's price is changed. Use .copy() and then .loc[row_mask, 'price'] = ...
    (never chained indexing like df[mask]['price'] = ..., which does nothing in modern pandas)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


if __name__ == "__main__":
    import sys
    from pathlib import Path as _Path
    sys.path.insert(0, str(_Path(__file__).resolve().parents[1]))   # find vinashop.py in the top folder
    from vinashop import load
    print(expensive_products(load("products"), 10_000_000))
