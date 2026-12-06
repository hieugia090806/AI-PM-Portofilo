"""Tests for Day 03. Run: python -m pytest -v"""
import pytest

from ticket_pricer import bmi_category, is_leap_year, ticket_price, triangle_type


@pytest.mark.parametrize("year, expected", [(2024, True), (2023, False), (1900, False), (2000, True), (2100, False)])
def test_is_leap_year(year, expected):
    assert is_leap_year(year) is expected


@pytest.mark.parametrize(
    "age, student, day, expected",
    [
        (3, False, "mon", 0),
        (3, False, "sat", 0),        # free stays free on weekends
        (6, False, "mon", 50_000),
        (17, True, "tue", 50_000),   # child price beats student price
        (18, False, "wed", 100_000),
        (20, True, "thu", 80_000),
        (64, False, "fri", 100_000),
        (65, False, "mon", 60_000),
        (20, True, "sun", 100_000),
        (30, False, " SAT ", 120_000),
    ],
)
def test_ticket_price(age, student, day, expected):
    assert ticket_price(age, student, day) == expected


def test_ticket_price_default_arguments():
    assert ticket_price(30) == 100_000


def test_ticket_price_negative_age():
    with pytest.raises(ValueError):
        ticket_price(-1)


@pytest.mark.parametrize(
    "weight, height, expected",
    [(50, 1.75, "Underweight"), (65, 1.75, "Normal"), (80, 1.75, "Overweight"), (100, 1.75, "Obese")],
)
def test_bmi_category(weight, height, expected):
    assert bmi_category(weight, height) == expected


def test_bmi_invalid():
    with pytest.raises(ValueError):
        bmi_category(70, 0)


@pytest.mark.parametrize(
    "sides, expected",
    [((3, 3, 3), "equilateral"), ((3, 3, 5), "isosceles"), ((5, 3, 3), "isosceles"),
     ((3, 4, 5), "scalene"), ((1, 2, 3), "invalid"), ((0, 1, 1), "invalid"), ((1, 10, 2), "invalid")],
)
def test_triangle_type(sides, expected):
    assert triangle_type(*sides) == expected
