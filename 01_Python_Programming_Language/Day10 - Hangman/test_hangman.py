"""Tests for Day 10. Run: python -m pytest -v"""
import random

import pytest

from hangman import apply_guess, choose_word, count_wrong, is_lost, is_won, mask_word, validate_guess


def test_choose_word_uses_rng_and_lowercases():
    rng = random.Random(0)          # a seeded random generator: same result every time
    words = ["Python", "Java", "Rust"]
    expected = random.Random(0).choice(words).lower()
    assert choose_word(words, rng) == expected


def test_choose_word_empty():
    with pytest.raises(ValueError):
        choose_word([])


def test_mask_word():
    assert mask_word("python", {"p", "t", "o", "n"}) == "p _ t _ o n"
    assert mask_word("abc", set()) == "_ _ _"
    assert mask_word("aa", {"a"}) == "a a"


@pytest.mark.parametrize(
    "text, guessed, expected",
    [(" A ", set(), (True, "a")), ("ab", set(), (False, "Please type one letter.")),
     ("", set(), (False, "Please type one letter.")), ("7", set(), (False, "Letters only.")),
     ("e", {"e"}, (False, "Already guessed."))],
)
def test_validate_guess(text, guessed, expected):
    assert validate_guess(text, guessed) == expected


def test_apply_guess_mutates_set():
    guessed = set()
    assert apply_guess("python", guessed, "y") is True
    assert apply_guess("python", guessed, "z") is False
    assert guessed == {"y", "z"}


def test_count_wrong():
    assert count_wrong("python", {"p", "z", "q", "y"}) == 2
    assert count_wrong("python", set()) == 0


def test_is_won():
    assert is_won("aab", {"a", "b"}) is True
    assert is_won("aab", {"a", "b", "z"}) is True
    assert is_won("aab", {"a"}) is False


def test_is_lost():
    assert is_lost("cat", set("qwerty")) is False          # 't' is correct -> 5 wrong
    assert is_lost("cat", set("qwerzy")) is True           # 6 wrong
    assert is_lost("cat", {"q"}, max_wrong=1) is True
