"""Day 01: NumPy Arrays 101. Fill in every TODO, then run: python -m pytest -v"""
import numpy as np


def to_array(values):
    """Turn a (nested) list of numbers into a float64 NumPy array."""
    # TODO: np.array(..., dtype=...)
    raise NotImplementedError("TODO: implement this")


def describe_array(a):
    """Return {'shape': tuple, 'ndim': int, 'size': int, 'dtype': str} for array a."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def empty_score_grid(n_students, n_units):
    """An integer grid of zeros with n_students rows and n_units columns."""
    # TODO: np.zeros with dtype=int
    raise NotImplementedError("TODO: implement this")


def even_numbers(n):
    """The first n even numbers starting at 0: [0, 2, 4, ...]. Use np.arange."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def grade_boundaries():
    """11 evenly spaced values from 0 to 100 inclusive: [0, 10, ..., 100]. Use np.linspace."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def reshape_weekly(daily):
    """Reshape a 1D array of daily values into weeks: shape (n_weeks, 7).

    Raise ValueError if the length is not a multiple of 7.
    """
    # TODO: daily.reshape(-1, 7)
    raise NotImplementedError("TODO: implement this")


def combine_units(unit_a, unit_b):
    """Put two 1D score arrays side by side: shape (n_students, 2). Use np.column_stack."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def sum_of_squares(n):
    """Return 0**2 + 1**2 + ... + (n-1)**2 as a Python int, using NumPy (no loop)."""
    # TODO: (np.arange(n) ** 2).sum(), then int(...)
    raise NotImplementedError("TODO: implement this")


if __name__ == "__main__":
    scores = to_array([[78, 85, 92], [64, 70, 58], [90, 88, 95]])
    print(scores, describe_array(scores), sep="\n")
    print(reshape_weekly(np.arange(14)))
