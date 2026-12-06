"""Day 14: Word Frequency Analyzer. Fill in every TODO, then run: python -m pytest -v"""
import string
from collections import Counter, defaultdict

STOPWORDS = frozenset({"the", "a", "an", "and", "or", "of", "to", "in", "is", "it", "for", "on", "with", "as", "are"})

SAMPLE = """
Python is a language for data. Python code is readable, and readable code is
easy to maintain. Machine learning with Python: data in, model out. A good model
needs good data, and good data needs clean code!
"""


def tokenize(text):
    """Return lower case words with punctuation stripped from both ends; no empty words."""
    # TODO: one comprehension is enough
    raise NotImplementedError("TODO: implement this")


def word_counts(words, stopwords=frozenset()):
    """Return a Counter of words, ignoring stopwords."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def top_words(text, n=5, stopwords=STOPWORDS):
    """Return [(word, count), ...] most frequent first; ties alphabetical."""
    # TODO: tokenize, count, then sorted(..., key=lambda pair: (-pair[1], pair[0]))[:n]
    raise NotImplementedError("TODO: implement this")


def group_by_length(words):
    """Return {length: sorted unique words} with keys ascending (a normal dict)."""
    groups = defaultdict(set)
    # TODO: fill groups, then return a dict comprehension over sorted(groups)
    raise NotImplementedError("TODO: implement this")


def first_letter_counts(words):
    """Return {first letter: how many words start with it}. Use a dict comprehension."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def flatten(nested):
    """Flatten one level: [[1, 2], [3]] -> [1, 2, 3]."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def transpose(matrix):
    """Return the transposed matrix as a list of lists using zip(*matrix)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def scoreboard(names, scores):
    """Return {name: score}. Different lengths -> ValueError."""
    # TODO
    raise NotImplementedError("TODO: implement this")


if __name__ == "__main__":
    print("Top 5 words:")
    for word, count in top_words(SAMPLE):
        print(f"  {word:<10} {count:>3}")
    print(group_by_length(tokenize(SAMPLE)))
