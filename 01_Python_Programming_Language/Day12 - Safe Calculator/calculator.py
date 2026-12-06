"""Day 12: Safe Calculator (exceptions). Fill in every TODO, then run: python -m pytest -v"""


class CalculatorError(Exception):
    """Base class for every calculator problem."""


class InvalidInputError(CalculatorError):
    """The user typed something that is not a valid number, operator or expression."""


class DivisionByZeroError(CalculatorError):
    """Division or modulo by zero."""


def parse_number(text):
    """Return text as a float, or raise InvalidInputError chained from the ValueError."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def calculate(a, op, b):
    """Apply op to a and b. Supported: + - * / // % **"""
    # TODO 1: check division by zero for "/", "//", "%"
    # TODO 2: unknown operator -> InvalidInputError(f"Unknown operator: '{op}'")
    raise NotImplementedError("TODO: implement this")


def evaluate(expression):
    """Evaluate 'number operator number' and return the result."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def safe_evaluate(expression):
    """Return (result, None) on success or (None, error message) on CalculatorError."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def evaluate_with_log(expression, log):
    """Append 'start: <expr>', evaluate, and ALWAYS append 'end: <expr>' (use finally)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def ask_number(prompt, input_func=input, max_tries=3):
    """Ask until a valid number is typed. After max_tries failures raise CalculatorError."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def main():
    print("Safe Calculator. Type expressions like '12 / 4'. Type q to quit.")
    # TODO: loop: read "calc> ", quit on q, otherwise safe_evaluate and print result or "⚠ message"
    raise NotImplementedError("TODO: implement this")


if __name__ == "__main__":
    main()
