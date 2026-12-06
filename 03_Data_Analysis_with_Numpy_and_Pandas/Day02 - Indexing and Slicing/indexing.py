"""Day 02: Indexing and slicing. temps is a (7, 24) array: 7 days x 24 hourly temperatures.

Fill in every TODO, then run: python -m pytest -v
"""
import numpy as np


def day_temps(temps, day):
    """All 24 temperatures of one day (row `day`)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def hour_temps(temps, hour):
    """The temperature at `hour` on every day (column `hour`)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def afternoons(temps):
    """Hours 12 to 17 (inclusive) of every day: shape (7, 6)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def weekend(temps):
    """The last two days (rows 5 and 6) using a negative slice."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def corners(m):
    """The four corner values [top-left, top-right, bottom-left, bottom-right] with fancy indexing."""
    # TODO: m[[0, 0, -1, -1], [0, -1, 0, -1]]
    raise NotImplementedError("TODO: implement this")


def hot_readings(temps, threshold):
    """A 1D array of every temperature strictly above threshold (boolean mask)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def hot_hours_per_day(temps, threshold):
    """How many hours each day were above threshold: shape (7,)."""
    # TODO: (temps > threshold).sum(axis=1)
    raise NotImplementedError("TODO: implement this")


def capped(temps, cap):
    """A COPY of temps where values above cap are replaced by cap. The input must not change."""
    # TODO: copy first, then assign through a mask
    raise NotImplementedError("TODO: implement this")


def pick_days(temps, days):
    """The rows for the given list of day numbers, in that order (fancy indexing)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


if __name__ == "__main__":
    rng = np.random.default_rng(2)
    t = (28 + 4 * np.sin(np.linspace(0, 2 * np.pi, 24)) + rng.normal(0, 1, (7, 24))).round(1)
    print(afternoons(t))
    print(hot_hours_per_day(t, 31))
