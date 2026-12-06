"""Day 09: pandas Series and DataFrames. Fill in every TODO, then run: python -m pytest -v"""
import pandas as pd


def price_series(prices):
    """A Series from a dict {product: price}, named 'price'."""
    # TODO: pd.Series(prices, name=...)
    raise NotImplementedError("TODO: implement this")


def products_frame(names, prices, stocks):
    """A DataFrame with columns product, price, stock (in that order)."""
    # TODO: pd.DataFrame({...})
    raise NotImplementedError("TODO: implement this")


def frame_info(df):
    """{'rows': int, 'columns': list of names, 'dtypes': {column: dtype as text}}"""
    # TODO
    raise NotImplementedError("TODO: implement this")


def with_stock_value(df):
    """A NEW DataFrame with an extra column stock_value = price * stock (use .assign; df must not change)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def indexed_by_product(df):
    """The same data with 'product' as the index."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def price_of(indexed, product):
    """Price of one product from a frame indexed by product (use .loc)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def series_summary(s):
    """{'mean': float rounded to 2, 'max': max value, 'most_expensive': index label of the max}"""
    # TODO: s.idxmax()
    raise NotImplementedError("TODO: implement this")


def most_valuable_first(df):
    """Rows sorted by price * stock, highest first, WITHOUT keeping a helper column.
    Tip: with_stock_value(...).sort_values(...).drop(columns=...)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def combine_stock(warehouse_a, warehouse_b):
    """Add two stock Series that do not have exactly the same products: missing products count as 0.
    Use a.add(b, fill_value=0) and return integers (astype(int))."""
    # TODO
    raise NotImplementedError("TODO: implement this")


if __name__ == "__main__":
    df = products_frame(["Wireless Mouse", "Rice Cooker", "Clean Code"], [290_000, 1_290_000, 380_000], [120, 35, 60])
    print(df, frame_info(df), with_stock_value(df), sep="\n\n")
