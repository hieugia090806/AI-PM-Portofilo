"""Tests for Day 06. Run: python -m pytest -v"""
from patterns import fizzbuzz, is_prime, multiplication_table, primes_up_to, pyramid, sum_of_digits, triangle


def test_fizzbuzz():
    assert fizzbuzz(15) == ["1", "2", "Fizz", "4", "Buzz", "Fizz", "7", "8", "Fizz", "Buzz",
                            "11", "Fizz", "13", "14", "FizzBuzz"]
    assert fizzbuzz(0) == []


def test_triangle():
    assert triangle(3) == "*\n**\n***"
    assert triangle(1) == "*"
    assert triangle(0) == ""


def test_pyramid():
    assert pyramid(3) == "  *\n ***\n*****"
    assert pyramid(1) == "*"


def test_multiplication_table():
    assert multiplication_table(3) == "   1   2   3\n   2   4   6\n   3   6   9"
    lines = multiplication_table(10).split("\n")
    assert len(lines) == 10
    assert lines[-1].endswith(" 100")


def test_is_prime():
    primes_below_30 = {2, 3, 5, 7, 11, 13, 17, 19, 23, 29}
    for n in range(-3, 30):
        assert is_prime(n) == (n in primes_below_30), f"is_prime({n}) is wrong"
    assert is_prime(7919) is True
    assert is_prime(7917) is False


def test_primes_up_to():
    assert primes_up_to(20) == [2, 3, 5, 7, 11, 13, 17, 19]
    assert primes_up_to(1) == []
    assert len(primes_up_to(100)) == 25


def test_sum_of_digits():
    assert sum_of_digits(2026) == 10
    assert sum_of_digits(0) == 0
    assert sum_of_digits(99999) == 45
