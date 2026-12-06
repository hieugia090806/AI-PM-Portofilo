"""Day 04: Grade Calculator (loops).

Fill in every TODO. Do not rename functions or parameters: the tests use them.
Run the tests:  python -m pytest -v
"""


def is_valid_score(score):
    """Return True if 0 <= score <= 100, otherwise False."""
    # TODO: Python allows chained comparisons: a <= x <= b
    raise NotImplementedError("TODO: implement this")


def to_letter_grade(score):
    """Convert a numeric score to a Swinburne grade: HD, D, C, P or N.

    Raise ValueError if the score is not valid.
    """
    # TODO 1: invalid -> raise ValueError(f"Invalid score: {score}")
    # TODO 2: if / elif / else, from the highest grade down
    raise NotImplementedError("TODO: implement this")


def calculate_average(scores):
    """Return the average of scores rounded to 2 decimals.

    Use a for loop (no sum()). Return 0.0 for an empty list.
    """
    # TODO: total = 0, add each score inside a for loop
    raise NotImplementedError("TODO: implement this")


def count_passed(scores):
    """Return how many scores are >= 50."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def highest_and_lowest(scores):
    """Return (highest, lowest) using a loop (no max()/min()).

    Return (None, None) for an empty list.
    """
    # TODO: highest = lowest = scores[0], then loop over scores[1:]
    raise NotImplementedError("TODO: implement this")


def read_score():
    """Ask for a score until a valid number in 0..100 is entered, then return it."""
    # TODO: while True:
    #   raw = input("Score: ")
    #   try float(raw); on ValueError print "  ⚠ Please enter a number." and continue
    #   if not is_valid_score(...) print "  ⚠ Score must be 0-100." and continue
    #   otherwise return the value
    raise NotImplementedError("TODO: implement this")


def main():
    subjects = []  # subject names
    scores = []    # scores at the same positions as subjects

    # TODO: while loop asking "Subject name (q to quit): "
    #   "q" (any case) -> break; empty name -> ask again
    #   call read_score() and append to both lists
    pass

    if not scores:
        print("No subjects entered. Bye!")
        return

    # TODO: print the report like README.md
    #   tip: f"{name:<12} {score:>5.1f}  {grade}"
    pass


if __name__ == "__main__":
    main()
