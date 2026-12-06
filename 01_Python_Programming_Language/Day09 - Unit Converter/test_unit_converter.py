"""Tests for Day 09. Run: python -m pytest -v"""
import inspect

import pytest

import unit_converter as uc


@pytest.mark.parametrize(
    "value, src, dst, expected",
    [(100, "C", "F", 212.0), (32, "f", "c", 0.0), (0, "C", "K", 273.15),
     (300, "K", "F", 80.33), (-40, "C", "F", -40.0), (25, "c", "c", 25)],
)
def test_convert_temperature(value, src, dst, expected):
    assert uc.convert_temperature(value, src, dst) == expected


def test_convert_temperature_unknown_unit():
    with pytest.raises(ValueError):
        uc.convert_temperature(10, "X", "C")
    with pytest.raises(ValueError):
        uc.convert_temperature(10, "C", "R")


@pytest.mark.parametrize(
    "value, src, dst, expected",
    [(5, "km", "mi", 3.1069), (1, "m", "cm", 100.0), (12, "in", "ft", 1.0), (1, "mi", "km", 1.6093)],
)
def test_convert_length(value, src, dst, expected):
    assert uc.convert_length(value, src, dst) == expected


def test_convert_length_unknown():
    with pytest.raises(ValueError):
        uc.convert_length(1, "parsec", "m")


def test_average_star_args():
    assert uc.average(8, 9, 10) == 9.0
    assert uc.average(5) == 5.0
    assert uc.average() == 0.0


def test_build_profile_kwargs():
    assert uc.build_profile("Hieu", uni="Swinburne", year=3) == {"name": "Hieu", "uni": "Swinburne", "year": 3}
    assert uc.build_profile("An") == {"name": "An"}


def test_apply_discount():
    assert uc.apply_discount(100) == 90.0
    assert uc.apply_discount(200, percent=50, max_discount=30) == 170.0
    assert uc.apply_discount(99.99, percent=15) == 84.99


def test_apply_discount_is_keyword_only():
    with pytest.raises(TypeError):
        uc.apply_discount(100, 20)


def test_make_multiplier():
    double, triple = uc.make_multiplier(2), uc.make_multiplier(3)
    assert callable(double)
    assert double(21) == 42
    assert triple(5) == 15


def test_compose():
    add_one = lambda x: x + 1  # noqa: E731
    double = uc.make_multiplier(2)
    assert uc.compose(double, add_one)(5) == 12
    assert uc.compose(add_one, double)(5) == 11


def test_every_function_has_a_docstring():
    for name, func in inspect.getmembers(uc, inspect.isfunction):
        if name != "main":
            assert func.__doc__, f"{name} needs a docstring"
