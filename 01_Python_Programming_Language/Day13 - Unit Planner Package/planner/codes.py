"""Functions about unit codes like 'COS30082'. This module must not import plan.py."""


def is_valid_code(code):
    """Return True for 3 upper case letters followed by 5 digits."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def split_code(code):
    """Return (prefix, number) e.g. ('COS', '30082'). Invalid code -> ValueError."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def unit_level(code):
    """Return the level (first digit of the number) as int."""
    # TODO: reuse split_code
    raise NotImplementedError("TODO: implement this")
