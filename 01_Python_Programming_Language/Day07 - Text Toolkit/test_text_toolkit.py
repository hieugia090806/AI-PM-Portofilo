"""Tests for Day 07. Run: python -m pytest -v"""
import pytest

from text_toolkit import acronym, caesar, count_vowels, is_palindrome, mask_email, reverse_words, slugify


def test_count_vowels():
    assert count_vowels("Hello World") == 3
    assert count_vowels("AEIOU aeiou") == 10
    assert count_vowels("rhythm") == 0


@pytest.mark.parametrize(
    "text, expected",
    [("racecar", True), ("A man, a plan, a canal: Panama", True), ("No 'x' in Nixon", True),
     ("hello", False), ("", True), ("12321", True), ("12 3", False)],
)
def test_is_palindrome(text, expected):
    assert is_palindrome(text) is expected


def test_reverse_words():
    assert reverse_words("I love Python") == "Python love I"
    assert reverse_words("  many   spaces here ") == "here spaces many"


def test_acronym():
    assert acronym("portable network graphics") == "PNG"
    assert acronym("Just-in-time") == "JIT"
    assert acronym("Applied Machine Learning") == "AML"


def test_caesar():
    assert caesar("abc", 1) == "bcd"
    assert caesar("xyz", 3) == "abc"
    assert caesar("Hello, World!", 3) == "Khoor, Zruog!"
    assert caesar("Khoor, Zruog!", -3) == "Hello, World!"
    assert caesar("Python 3.12", 26) == "Python 3.12"


def test_mask_email():
    assert mask_email("giahieu@gmail.com") == "g*****u@gmail.com"
    assert mask_email("ab@x.com") == "**@x.com"
    assert mask_email("abc@x.com") == "a*c@x.com"


@pytest.mark.parametrize("bad", ["no-at-sign.com", "@gmail.com", "user@"])
def test_mask_email_invalid(bad):
    with pytest.raises(ValueError):
        mask_email(bad)


def test_slugify():
    assert slugify("  Hello World! Python 101 ") == "hello-world-python-101"
    assert slugify("C++ & Java -- 2026") == "c-java-2026"
    assert slugify("already-a-slug") == "already-a-slug"
