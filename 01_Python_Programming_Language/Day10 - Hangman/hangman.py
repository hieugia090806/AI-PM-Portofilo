"""Day 10: Hangman (Phase 1 milestone). Fill in every TODO, then run: python -m pytest -v"""
import random

MAX_WRONG = 6
WORDS = ["python", "variable", "function", "dictionary", "swinburne", "machine", "learning", "network"]

STAGES = [
    "  +---+\n  |   |\n      |\n      |\n      |\n=========",
    "  +---+\n  |   |\n  O   |\n      |\n      |\n=========",
    "  +---+\n  |   |\n  O   |\n  |   |\n      |\n=========",
    "  +---+\n  |   |\n  O   |\n /|   |\n      |\n=========",
    "  +---+\n  |   |\n  O   |\n /|\\  |\n      |\n=========",
    "  +---+\n  |   |\n  O   |\n /|\\  |\n /    |\n=========",
    "  +---+\n  |   |\n  O   |\n /|\\  |\n / \\  |\n=========",
]


def choose_word(words, rng=random):
    """Return a random word (lower case) from words. Empty list -> ValueError."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def mask_word(word, guessed):
    """Return the word with unguessed letters as '_', separated by spaces."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def validate_guess(text, guessed):
    """Return (True, letter) for a valid new letter, else (False, reason)."""
    # TODO: strip + lower, then check length, isalpha, already in guessed
    raise NotImplementedError("TODO: implement this")


def apply_guess(word, guessed, letter):
    """Add letter to guessed (in place). Return True if letter is in word."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def count_wrong(word, guessed):
    """Return how many guessed letters are not in word."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def is_won(word, guessed):
    """Return True if every letter of word has been guessed."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def is_lost(word, guessed, max_wrong=MAX_WRONG):
    """Return True if the number of wrong guesses reached max_wrong."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def main():
    # TODO: word = choose_word(WORDS); guessed = set()
    #   while not won and not lost:
    #       print the stage, the masked word, guessed letters and wrong count
    #       read input, validate_guess, print the reason if invalid, else apply_guess
    #   print a win or lose message with the word
    raise NotImplementedError("TODO: implement this")


if __name__ == "__main__":
    main()
