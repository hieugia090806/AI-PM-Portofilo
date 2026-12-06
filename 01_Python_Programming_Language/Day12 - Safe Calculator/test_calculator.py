"""Tests for Day 12. Run: python -m pytest -v"""
import pytest

from calculator import (
    CalculatorError,
    DivisionByZeroError,
    InvalidInputError,
    ask_number,
    calculate,
    evaluate,
    evaluate_with_log,
    parse_number,
    safe_evaluate,
)


def test_hierarchy():
    assert issubclass(InvalidInputError, CalculatorError)
    assert issubclass(DivisionByZeroError, CalculatorError)


def test_parse_number():
    assert parse_number("3.5") == 3.5
    assert parse_number(" -2 ") == -2.0


def test_parse_number_chains_error():
    with pytest.raises(InvalidInputError) as info:
        parse_number("abc")
    assert isinstance(info.value.__cause__, ValueError), "use 'raise ... from err'"


@pytest.mark.parametrize(
    "a, op, b, expected",
    [(2, "+", 3, 5), (2, "-", 3, -1), (2, "*", 3, 6), (7, "/", 2, 3.5),
     (7, "//", 2, 3), (7, "%", 2, 1), (2, "**", 10, 1024)],
)
def test_calculate(a, op, b, expected):
    assert calculate(a, op, b) == expected


@pytest.mark.parametrize("op", ["/", "//", "%"])
def test_division_by_zero(op):
    with pytest.raises(DivisionByZeroError, match="Cannot divide by zero"):
        calculate(1, op, 0)


def test_unknown_operator():
    with pytest.raises(InvalidInputError, match="Unknown operator: 'plus'"):
        calculate(1, "plus", 2)


def test_evaluate():
    assert evaluate("12 / 4") == 3.0
    assert evaluate("  2   **  3 ") == 8


@pytest.mark.parametrize("expr", ["hello", "1 +", "1 + 2 + 3", ""])
def test_evaluate_wrong_shape(expr):
    with pytest.raises(InvalidInputError, match="Expected 'number operator number'"):
        evaluate(expr)


def test_safe_evaluate():
    assert safe_evaluate("1 + 1") == (2, None)
    assert safe_evaluate("5 / 0") == (None, "Cannot divide by zero")
    assert safe_evaluate("x + 1") == (None, "Not a number: 'x'")


def test_safe_evaluate_does_not_hide_other_errors():
    with pytest.raises(AttributeError):
        safe_evaluate(None)          # None.split() is a programming bug, not a user error


def test_evaluate_with_log_always_logs_end():
    log = []
    assert evaluate_with_log("1 + 2", log) == 3
    with pytest.raises(DivisionByZeroError):
        evaluate_with_log("1 / 0", log)
    assert log == ["start: 1 + 2", "end: 1 + 2", "start: 1 / 0", "end: 1 / 0"]


def test_ask_number_retries():
    answers = iter(["x", "y", "42"])
    assert ask_number("n: ", input_func=lambda _: next(answers)) == 42.0


def test_ask_number_gives_up():
    with pytest.raises(CalculatorError, match="Too many invalid attempts"):
        ask_number("n: ", input_func=lambda _: "nope", max_tries=3)
