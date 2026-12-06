"""Day 28: Performance: vectorise, read in chunks, measure. Fill in every TODO, then run: python -m pytest -v"""
import time

import numpy as np
import pandas as pd


def revenue_loop(items):
    """SLOW reference (given): total revenue with iterrows."""
    total = 0.0
    for _, row in items.iterrows():
        total += row["quantity"] * row["unit_price"] * (1 - row["discount"])
    return round(total, 2)


def revenue_apply(items):
    """Same result with .apply(..., axis=1) (still slow, but common). Rounded to 2."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def revenue_vectorised(items):
    """Same result with whole-column arithmetic (fast). Rounded to 2, as a Python float."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def revenue_numpy(items):
    """Same result on the underlying NumPy arrays (.to_numpy()), rounded to 2."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def add_revenue_eval(items):
    """A copy with a revenue column computed by df.eval("revenue = quantity * unit_price * (1 - discount)")."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def best_time(func, *args, repeat=3):
    """Run func(*args) `repeat` times and return the fastest duration in seconds (time.perf_counter)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def revenue_by_status_chunked(path, chunksize=50_000):
    """Read a large CSV (columns status, quantity, unit_price, discount) in chunks with
    pd.read_csv(..., chunksize=..., usecols=...), add up revenue per status across chunks, and return a Series
    sorted by status, rounded to 2. Never hold the whole file in memory."""
    # TODO
    raise NotImplementedError("TODO: implement this")


if __name__ == "__main__":
    import sys
    from pathlib import Path as _Path
    sys.path.insert(0, str(_Path(__file__).resolve().parents[1]))   # find vinashop.py in the top folder
    from vinashop import load
    items = pd.concat([load("order_items")] * 20, ignore_index=True)
    for f in [revenue_loop, revenue_apply, revenue_vectorised, revenue_numpy]:
        print(f"{f.__name__:<20} {best_time(f, items) * 1000:8.2f} ms")
