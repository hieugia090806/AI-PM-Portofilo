"""Tests for Day 04. Run: python -m pytest -v"""
import pytest

from grade_calculator import (
    calculate_average,
    count_passed,
    highest_and_lowest,
    is_valid_score,
    read_score,
    to_letter_grade,
)


def test_valid_scores():
    assert is_valid_score(0) is True
    assert is_valid_score(100) is True
    assert is_valid_score(55.5) is True


def test_invalid_scores():
    assert is_valid_score(-1) is False
    assert is_valid_score(100.01) is False


@pytest.mark.parametrize(
    "score, expected",
    [(100, "HD"), (80, "HD"), (79.99, "D"), (70, "D"), (69.9, "C"), (60, "C"),
     (59, "P"), (50, "P"), (49.99, "N"), (0, "N")],
)
def test_letter_grade_boundaries(score, expected):
    assert to_letter_grade(score) == expected


def test_letter_grade_rejects_invalid():
    with pytest.raises(ValueError):
        to_letter_grade(101)
    with pytest.raises(ValueError):
        to_letter_grade(-5)


def test_average_basic():
    assert calculate_average([85, 72]) == 78.5


def test_average_rounds_to_two_decimals():
    assert calculate_average([70, 80, 81]) == 77.0
    assert calculate_average([1, 2, 2]) == 1.67


def test_average_empty():
    assert calculate_average([]) == 0.0


def test_count_passed():
    assert count_passed([49.9, 50, 90, 10]) == 2
    assert count_passed([]) == 0


def test_highest_and_lowest():
    assert highest_and_lowest([72, 85, 40, 66]) == (85, 40)
    assert highest_and_lowest([55]) == (55, 55)


def test_highest_and_lowest_empty():
    assert highest_and_lowest([]) == (None, None)


def test_read_score_retries_until_valid(monkeypatch, capsys):
    # monkeypatch replaces input() with fake answers (you will learn this on Day 27)
    answers = iter(["abc", "150", "72.5"])
    monkeypatch.setattr("builtins.input", lambda prompt="": next(answers))
    assert read_score() == 72.5
    out = capsys.readouterr().out
    assert "Please enter a number" in out
    assert "0-100" in out
