"""Day 21: Working with text (.str) and JSON columns. Fill in every TODO, then run: python -m pytest -v"""
import json

import pandas as pd


def email_domains(customers):
    """Number of customers per email domain (text after '@'), most common first. Missing emails are ignored."""
    # TODO: .str.split("@").str[1] or .str.extract
    raise NotImplementedError("TODO: implement this")


def extract_unit_codes(text):
    """From a Series of free text, extract every unit code (3 upper case letters + 5 digits) with .str.extractall.
    Return a plain list of codes in order of appearance."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def keyword_flags(reviews, keywords):
    """DataFrame with one boolean column per keyword: True if the comment contains it (any case).
    Missing comments count as False. Index = reviews' index."""
    # TODO: str.contains(..., case=False, na=False)
    raise NotImplementedError("TODO: implement this")


def top_words(reviews, n=5):
    """The n most common words in all comments: lower case, split on spaces, explode, value_counts.
    Return a Series (word -> count). Ties are broken alphabetically (sort by count desc, then word)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def parse_properties(events):
    """Turn the JSON text column 'properties' into columns: return events' event_id and event_type plus
    product_id, device, source and value (NaN when missing). Use json.loads + pd.json_normalize."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def mask_emails(customers):
    """Series where each email keeps its first letter and domain, e.g. 'lan.nguyen@gmail.com' -> 'l***@gmail.com'.
    Use .str.replace with a regex and a group. Missing stays missing."""
    # TODO: r"^(.)[^@]*(@.*)$" -> r"\1***\2"
    raise NotImplementedError("TODO: implement this")


def name_initials(customers):
    """Series like 'L.N.' from first_name 'Lan' and last_name 'Nguyen' (first letters, upper case, each followed by '.')."""
    # TODO: .str[0]
    raise NotImplementedError("TODO: implement this")


if __name__ == "__main__":
    import sys
    from pathlib import Path as _Path
    sys.path.insert(0, str(_Path(__file__).resolve().parents[1]))   # find vinashop.py in the top folder
    from vinashop import load
    print(email_domains(load("customers")), top_words(load("reviews")), sep="\n\n")
