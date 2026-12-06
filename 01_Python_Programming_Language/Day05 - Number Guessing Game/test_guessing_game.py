"""Tests for Day 05. Run: python -m pytest -v"""
import pytest

from guessing_game import check_guess, computer_guesses, max_attempts_needed, parse_guess, play_round


def test_check_guess():
    assert check_guess(50, 10) == "too low"
    assert check_guess(50, 90) == "too high"
    assert check_guess(50, 50) == "correct"


@pytest.mark.parametrize(
    "text, expected",
    [("42", 42), ("  7 ", 7), ("100", 100), ("1", 1), ("0", None), ("101", None),
     ("abc", None), ("4.5", None), ("", None), ("-3", None)],
)
def test_parse_guess(text, expected):
    assert parse_guess(text) == expected


def test_parse_guess_custom_range():
    assert parse_guess("500", 1, 1000) == 500


def test_max_attempts_needed():
    assert max_attempts_needed(1, 100) == 7
    assert max_attempts_needed(1, 1) == 1
    assert max_attempts_needed(1, 1000) == 10


def test_play_round():
    assert play_round(37, [50, 25, 37]) == 3
    assert play_round(10, [10]) == 1
    assert play_round(10, [1, 2, 3]) == -1
    assert play_round(10, []) == -1


def test_computer_guesses_example():
    assert computer_guesses(37) == [50, 25, 37]


def test_computer_always_wins_in_seven():
    for secret in range(1, 101):
        guesses = computer_guesses(secret)
        assert guesses[-1] == secret
        assert len(guesses) <= 7
