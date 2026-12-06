"""Tests for Day 14. Run: python -m pytest -v"""
from collections import Counter

import pytest

from word_freq import (
    SAMPLE,
    first_letter_counts,
    flatten,
    group_by_length,
    scoreboard,
    tokenize,
    top_words,
    transpose,
    word_counts,
)


def test_tokenize():
    assert tokenize("Hello, World! Don't panic...") == ["hello", "world", "don't", "panic"]
    assert tokenize("  -- ... !! ") == []


def test_word_counts():
    counts = word_counts(["a", "b", "a", "the"], stopwords={"the"})
    assert isinstance(counts, Counter)
    assert counts == Counter({"a": 2, "b": 1})


def test_top_words_sample():
    assert top_words(SAMPLE, n=4) == [("data", 4), ("code", 3), ("good", 3), ("python", 3)]


def test_top_words_ties_alphabetical():
    assert top_words("b a c b a", n=3, stopwords=frozenset()) == [("a", 2), ("b", 2), ("c", 1)]


def test_group_by_length():
    result = group_by_length(["hi", "yo", "hi", "cat", "a"])
    assert result == {1: ["a"], 2: ["hi", "yo"], 3: ["cat"]}
    assert type(result) is dict
    assert list(result) == [1, 2, 3]


def test_first_letter_counts():
    assert first_letter_counts(["apple", "avocado", "banana"]) == {"a": 2, "b": 1}
    assert first_letter_counts([]) == {}


def test_flatten():
    assert flatten([[1, 2], [3], []]) == [1, 2, 3]


def test_transpose():
    assert transpose([[1, 2, 3], [4, 5, 6]]) == [[1, 4], [2, 5], [3, 6]]
    assert transpose([]) == []


def test_scoreboard():
    assert scoreboard(["An", "Binh"], [90, 75]) == {"An": 90, "Binh": 75}
    with pytest.raises(ValueError):
        scoreboard(["An"], [1, 2])
