"""Day 07: Text Toolkit. Fill in every TODO, then run: python -m pytest -v"""

VOWELS = "aeiou"


def count_vowels(text):
    """Return the number of vowels (a, e, i, o, u) in text, ignoring case."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def is_palindrome(text):
    """Return True if text reads the same backwards, ignoring case and non alphanumerics."""
    # TODO: build a cleaned lower case string first, then compare with its reverse [::-1]
    raise NotImplementedError("TODO: implement this")


def reverse_words(sentence):
    """Return the words of sentence in reverse order, separated by single spaces."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def acronym(phrase):
    """Return the upper case acronym of phrase. Hyphens also separate words."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def caesar(text, shift):
    """Shift every letter by shift positions (wrapping), keep case, keep other chars."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def mask_email(email):
    """Mask the local part of an email, e.g. 'giahieu@gmail.com' -> 'g*****u@gmail.com'."""
    # TODO: use .partition("@"); raise ValueError if there is no "@" or the local part is empty
    raise NotImplementedError("TODO: implement this")


def slugify(title):
    """Return a URL friendly slug: lower case, alphanumerics, single hyphens."""
    # TODO
    raise NotImplementedError("TODO: implement this")


if __name__ == "__main__":
    print(count_vowels("Swinburne University"))
    print(is_palindrome("A man, a plan, a canal: Panama"))
    print(reverse_words("I love Python"))
    print(acronym("Applied Machine Learning"))
    secret = caesar("Hello, World!", 3)
    print(secret, "->", caesar(secret, -3))
    print(mask_email("giahieu@gmail.com"))
    print(slugify("  Hello World! Python 101 "))
