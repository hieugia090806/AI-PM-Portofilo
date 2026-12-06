"""Day 14: Dates and times with the .dt accessor. The dataset's "today" is 2026-06-30.

Fill in every TODO, then run: python -m pytest -v
"""
import pandas as pd

TODAY = pd.Timestamp("2026-06-30")
WEEKDAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]


def add_date_parts(orders):
    """New frame with year, month (numbers), weekday (name, e.g. 'Monday') and is_weekend (bool) from order_date."""
    # TODO: .dt.year, .dt.month, .dt.day_name(), .dt.dayofweek >= 5
    raise NotImplementedError("TODO: implement this")


def orders_per_weekday(orders):
    """Number of orders per weekday name, in calendar order Monday..Sunday (use .reindex(WEEKDAYS))."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def orders_per_month(orders):
    """Number of orders per month as a Series indexed by 'YYYY-MM' strings, sorted by month (.dt.strftime)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def payment_hours(payments):
    """Number of payments per hour of day (0-23) that occurs, sorted by hour."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def days_since_signup(customers, today=TODAY):
    """Whole days from signup_date to today for each customer (an integer Series)."""
    # TODO: (today - s).dt.days
    raise NotImplementedError("TODO: implement this")


def recent_orders(orders, days, today=TODAY):
    """Orders placed in the last `days` days: order_date >= today - pd.Timedelta(days=days)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def due_dates(orders, business_days=3):
    """For each order, the date `business_days` working days after order_date (pd.offsets.BDay)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def calendar(start, end):
    """Every date from start to end inclusive as a DatetimeIndex (pd.date_range)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def daily_orders_with_zeros(orders, start, end):
    """Orders per day for every day from start to end, 0 when there were none: a Series indexed by date.
    Count per order_date, then .reindex(calendar(start, end), fill_value=0)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


if __name__ == "__main__":
    import sys
    from pathlib import Path as _Path
    sys.path.insert(0, str(_Path(__file__).resolve().parents[1]))   # find vinashop.py in the top folder
    from vinashop import load
    o = load("orders")
    print(orders_per_weekday(o), orders_per_month(o).tail(), sep="\n\n")
