"""Day 05: Number Guessing Game. Fill in every TODO, then run: python -m pytest -v"""
import random


def check_guess(secret, guess):
    """Return 'too low', 'too high' or 'correct'."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def parse_guess(text, low=1, high=100):
    """Return text as an int if it is a whole number in low..high, else None."""
    # TODO: strip spaces, use .isdigit(), then convert with int()
    raise NotImplementedError("TODO: implement this")


def max_attempts_needed(low, high):
    """Return the number of guesses binary search needs in the worst case."""
    # TODO: while loop, halve size each time and count
    raise NotImplementedError("TODO: implement this")


def play_round(secret, guesses):
    """Return the 1 based attempt number of the first correct guess, or -1."""
    # TODO: for ... else with enumerate(guesses, start=1)
    raise NotImplementedError("TODO: implement this")


def computer_guesses(secret, low=1, high=100):
    """Return the list of guesses the computer makes using binary search."""
    # TODO: guesses = []; while True: guess the middle, append, check, move low/high
    raise NotImplementedError("TODO: implement this")


def main():
    # TODO: loop for "play again"; inside it:
    #   secret = random.randint(1, 100); attempts allowed = max_attempts_needed(1, 100)
    #   ask "Guess #n: ", use parse_guess, print the hint, stop on correct
    #   after the loop, if not guessed print the secret
    raise NotImplementedError("TODO: implement this")


if __name__ == "__main__":
    main()
