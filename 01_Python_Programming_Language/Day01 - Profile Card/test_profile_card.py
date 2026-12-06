"""Tests for Day 01. Run: python -m pytest -v"""
from profile_card import calculate_age, format_profile, make_greeting, type_name, years_until


def test_make_greeting():
    assert make_greeting("Hieu") == "Hello, Hieu! Welcome to Python."
    assert make_greeting("An") == "Hello, An! Welcome to Python."


def test_calculate_age():
    assert calculate_age(2006, 2026) == 20
    assert calculate_age(2000, 2000) == 0


def test_years_until():
    assert years_until(30, 20) == 10
    assert years_until(18, 18) == 0


def test_type_name():
    assert type_name(5) == "int"
    assert type_name(3.5) == "float"
    assert type_name("hi") == "str"
    assert type_name(True) == "bool"


def test_format_profile_shape():
    card = format_profile("Hieu", 20, "Swinburne", "Computer Science")
    lines = card.split("\n")
    assert len(lines) == 6
    assert all(len(line) == 40 for line in lines), "every line must be 40 chars wide"


def test_format_profile_content():
    lines = format_profile("Hieu", 20, "Swinburne", "Computer Science").split("\n")
    assert lines[0] == "+" + "-" * 38 + "+"
    assert lines[-1] == lines[0]
    assert lines[1] == "| Name       : Hieu                    |"
    assert lines[2] == "| Age        : 20                      |"
    assert lines[3].startswith("| University : Swinburne")
    assert lines[4].startswith("| Course     : Computer Science")
