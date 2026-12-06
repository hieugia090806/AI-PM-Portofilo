"""Day 16: Merging and joining tables (pandas' JOIN). Fill in every TODO, then run: python -m pytest -v"""
import pandas as pd


def orders_with_customer(orders, customers):
    """Inner merge on customer_id. Columns: order_id, order_date, first_name, last_name. Sorted by order_id."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def products_with_category(products, categories):
    """Products with their category name. Both tables have a column 'name': rename them first so the result has
    columns product and category (not name_x / name_y). Sorted by category, then product."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def customers_without_orders(customers, orders):
    """Customers with no order: left merge with indicator=True, keep '_merge' == 'left_only'.
    Columns: customer_id, first_name, signup_date. Sorted by customer_id."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def revenue_by_region(payments, orders, customers, cities):
    """Total payments per region (payments -> orders -> customers -> cities), largest first."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def items_with_products(order_items, products):
    """order_items with product name and current list price (renamed list_price), using
    validate='many_to_one' so pandas raises if products had duplicate ids. Keep order_items' row order."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def stack_monthly_files(frames):
    """Stack several DataFrames with the same columns on top of each other with a fresh 0..n-1 index (pd.concat)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def fan_out_demo(orders, payments, order_items):
    """Show the join fan-out trap. Return {'correct': total of payments.amount,
    'inflated': total of payments.amount after merging payments with order_items on order_id}."""
    # TODO
    raise NotImplementedError("TODO: implement this")


if __name__ == "__main__":
    import sys
    from pathlib import Path as _Path
    sys.path.insert(0, str(_Path(__file__).resolve().parents[1]))   # find vinashop.py in the top folder
    from vinashop import load
    print(revenue_by_region(load("payments"), load("orders"), load("customers"), load("cities")))
