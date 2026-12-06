"""Tests for Day 01. Run: python -m pytest -v"""
import numpy as np
import pytest

import arrays101 as m
from checker import Expected

E = Expected(__file__)


def test_to_array():
    a = m.to_array([[78, 85, 92], [64, 70, 58]])
    assert isinstance(a, np.ndarray) and a.dtype == np.float64
    E.check("to_array", a)


def test_describe_array():
    assert m.describe_array(np.zeros((3, 4))) == {"shape": (3, 4), "ndim": 2, "size": 12, "dtype": "float64"}
    assert m.describe_array(np.arange(5))["ndim"] == 1


def test_empty_score_grid():
    g = m.empty_score_grid(4, 3)
    assert g.shape == (4, 3) and np.issubdtype(g.dtype, np.integer) and g.sum() == 0


def test_even_numbers():
    E.check("even_numbers", m.even_numbers(6))
    assert len(m.even_numbers(0)) == 0


def test_grade_boundaries():
    E.check("grade_boundaries", m.grade_boundaries())


def test_reshape_weekly():
    E.check("reshape_weekly", m.reshape_weekly(np.arange(21)))
    with pytest.raises(ValueError):
        m.reshape_weekly(np.arange(10))


def test_combine_units():
    E.check("combine_units", m.combine_units(np.array([70, 80, 90]), np.array([60, 75, 85])))


def test_sum_of_squares():
    assert m.sum_of_squares(4) == 14
    assert type(m.sum_of_squares(10)) is int
    E.check("sum_of_squares_big", m.sum_of_squares(100_000))
