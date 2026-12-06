"""Day 03: Ticket Pricer. Fill in every TODO, then run: python -m pytest -v"""

WEEKEND = ("sat", "sun")
WEEKEND_SURCHARGE = 20_000


def is_leap_year(year):
    """Return True if year is a leap year in the Gregorian calendar."""
    # TODO: one boolean expression using %, and, or
    raise NotImplementedError("TODO: implement this")


def ticket_price(age, is_student=False, day="mon"):
    """Return the ticket price in VND following the table in README.md."""
    # TODO 1: negative age -> raise ValueError
    # TODO 2: decide the base price with if / elif / else
    # TODO 3: normalise day with .strip().lower(); add the weekend surcharge for paid tickets
    raise NotImplementedError("TODO: implement this")


def bmi_category(weight_kg, height_m):
    """Return 'Underweight', 'Normal', 'Overweight' or 'Obese'."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def triangle_type(a, b, c):
    """Return 'invalid', 'equilateral', 'isosceles' or 'scalene'."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def main():
    # TODO: ask for age (int), student y/n, and day; print the price nicely, e.g.
    #       "Your ticket: 80,000 VND"
    raise NotImplementedError("TODO: implement this")


if __name__ == "__main__":
    main()
