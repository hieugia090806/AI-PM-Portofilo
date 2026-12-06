"""Day 18: Regex Validators. Fill in every TODO, then run: python -m pytest -v"""
import re
import secrets
import string

SYMBOLS = "!@#$%^&*-_=+?"


def password_strength(password):
    """Return (score 0-5, 'weak' | 'medium' | 'strong')."""
    # TODO: use re.search for each rule
    raise NotImplementedError("TODO: implement this")


def is_valid_email(email):
    """Return True for a reasonable email address."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def is_valid_vn_phone(phone):
    """Return True for a Vietnamese mobile number (0 or +84, then 3/5/7/8/9, then 8 digits)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def parse_student_email(email):
    """Return {'student_id', 'domain'} for <digits>@student.swin.edu.au, else None."""
    # TODO: named groups (?P<student_id>...) and (?P<domain>...)
    raise NotImplementedError("TODO: implement this")


def extract_unit_codes(text):
    """Return unique unit codes (AAA99999) in order of appearance."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def extract_hashtags(text):
    """Return unique lower case hashtags (without '#') in order of appearance."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def redact_phones(text):
    """Replace 10 digit numbers starting with 0 by '[PHONE]'."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def generate_password(length=12):
    """Return a secure random password with lower, upper, digit and symbol characters."""
    # TODO
    raise NotImplementedError("TODO: implement this")


if __name__ == "__main__":
    for pw in ["hieu2006", "Hieu2006", "Hieu@2006!"]:
        print(pw, password_strength(pw))
    print(is_valid_vn_phone("+84 912 345 678"))
    print(parse_student_email("105565520@student.swin.edu.au"))
    print(extract_unit_codes("Enrolled in COS30082, INF10025 and cos40005"))
    print(redact_phones("Call me at 0912345678 or 0987654321."))
    print(generate_password())
