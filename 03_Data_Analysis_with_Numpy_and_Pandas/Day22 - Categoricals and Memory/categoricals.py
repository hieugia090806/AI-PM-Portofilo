"""Day 22: Categorical data and memory optimisation. Fill in every TODO, then run: python -m pytest -v"""
import pandas as pd

STATUS_ORDER = ["pending", "shipped", "delivered", "returned", "cancelled"]


def memory_mb(df):
    """Total memory of df in MB (deep=True), rounded to 4."""
    # TODO: df.memory_usage(deep=True).sum() / 1_000_000
    raise NotImplementedError("TODO: implement this")


def to_category(df, columns):
    """A copy with the given columns converted to the 'category' dtype."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def ordered_status(orders):
    """The status column as an ORDERED categorical following STATUS_ORDER (pd.CategoricalDtype(..., ordered=True))."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def not_yet_delivered(orders):
    """Orders whose status comes BEFORE 'delivered' in business order (compare the ordered categorical with <)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def status_counts_all(orders):
    """Counts per status in STATUS_ORDER order, including statuses with 0 orders, from the ordered categorical
    (value_counts(sort=False))."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def downcast(df):
    """A copy where integer columns are downcast (pd.to_numeric(..., downcast='integer')) and float columns
    downcast to float32 (downcast='float')."""
    # TODO: loop over df.select_dtypes(...).columns
    raise NotImplementedError("TODO: implement this")


def optimise(df, max_unique_share=0.5):
    """Downcast numbers AND convert text columns whose share of unique values is <= max_unique_share to category.
    Return (optimised_df, saving_pct) where saving_pct = (1 - new_memory / old_memory) * 100 rounded to 1."""
    # TODO
    raise NotImplementedError("TODO: implement this")


if __name__ == "__main__":
    import sys
    from pathlib import Path as _Path
    sys.path.insert(0, str(_Path(__file__).resolve().parents[1]))   # find vinashop.py in the top folder
    from vinashop import load
    e = load("events")
    opt, saving = optimise(e)
    print(e.dtypes, opt.dtypes, f"saved {saving}%", sep="\n\n")
