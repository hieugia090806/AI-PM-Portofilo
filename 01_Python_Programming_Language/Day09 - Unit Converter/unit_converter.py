"""Day 09: Unit Converter (functions in depth).

Fill in every TODO, then run: python -m pytest -v
"""

LENGTH_TO_METRES = {
    "mm": 0.001,
    "cm": 0.01,
    "m": 1.0,
    "km": 1000.0,
    "in": 0.0254,
    "ft": 0.3048,
    "mi": 1609.344,
}


def convert_temperature(value, from_unit, to_unit):
    """Convert between 'C', 'F' and 'K' (any case). Round to 2 decimals.

    Raise ValueError for an unknown unit.
    """
    # TODO 1: normalise units with .upper()
    # TODO 2: convert value to Celsius
    # TODO 3: convert Celsius to to_unit
    raise NotImplementedError("TODO: implement this")


def convert_length(value, from_unit, to_unit):
    """Convert a length using LENGTH_TO_METRES. Round to 4 decimals."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def average(*numbers):
    """Return the average of any number of numbers; 0.0 if none are given."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def build_profile(name, **details):
    """Return a dict with 'name' plus every keyword argument."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def apply_discount(price, *, percent=10, max_discount=None):
    """Return the discounted price (2 decimals). The discount is capped by max_discount."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def make_multiplier(factor):
    """Return a function that multiplies its argument by factor."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def compose(f, g):
    """Return a function h such that h(x) == f(g(x))."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def main():
    # TODO: menu "1) Temperature  2) Length  0) Exit"; ask value and units, print the result
    #       catch ValueError and print a friendly message
    raise NotImplementedError("TODO: implement this")


if __name__ == "__main__":
    main()
