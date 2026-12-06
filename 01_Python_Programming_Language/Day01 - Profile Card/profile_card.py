"""Day 01: Profile Card.

Fill in every TODO. Do not rename functions or parameters: the tests use them.
Run the tests with:  python -m pytest -v
"""

CARD_WIDTH = 40  # every line of the card is exactly 40 characters


def make_greeting(name):
    """Return 'Hello, <name>! Welcome to Python.'"""
    # TODO: use an f-string
    raise NotImplementedError("TODO: implement this")


def calculate_age(birth_year, current_year):
    """Return the age in whole years (simple subtraction)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def years_until(target_age, age):
    """Return how many years are left until target_age."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def type_name(value):
    """Return the name of the value's type, e.g. 'int', 'str', 'float', 'bool'."""
    # TODO: type(value) gives the class, .__name__ gives its name as text
    raise NotImplementedError("TODO: implement this")


def format_profile(name, age, university, course):
    """Return the profile card as a single string (lines joined by newlines).

    The card has 6 lines: border, 4 rows (Name, Age, University, Course), border.
    Each line is exactly CARD_WIDTH characters long.
    """
    # TODO 1: border = "+" + "-" * (CARD_WIDTH - 2) + "+"
    # TODO 2: write a small helper inside this function, or repeat yourself:
    #         content = f"{'Name':<10} : {name}"
    #         row = "| " + f"{content:<{CARD_WIDTH - 4}}" + " |"
    # TODO 3: return "\n".join([...all six lines...])
    raise NotImplementedError("TODO: implement this")


def main():
    # TODO 1: ask for name, birth year (convert to int), university, course
    # TODO 2: compute the age with calculate_age(birth_year, 2026)
    # TODO 3: print format_profile(...), then make_greeting(name)
    # TODO 4: print f"You will turn 30 in {years_until(30, age)} years."
    raise NotImplementedError("TODO: implement this")


if __name__ == "__main__":
    main()
