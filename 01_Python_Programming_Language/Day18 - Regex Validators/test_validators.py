"""Tests for Day 18. Run: python -m pytest -v"""
import string

import pytest

from validators import (
    SYMBOLS,
    extract_hashtags,
    extract_unit_codes,
    generate_password,
    is_valid_email,
    is_valid_vn_phone,
    parse_student_email,
    password_strength,
    redact_phones,
)


@pytest.mark.parametrize(
    "pw, expected",
    [("", (0, "weak")), ("hieu2006", (3, "medium")), ("abc", (1, "weak")), ("Hieu2006", (4, "medium")),
     ("Hieu@2006!", (5, "strong")), ("HIEU", (1, "weak")), ("a b c d e", (3, "medium"))],
)
def test_password_strength(pw, expected):
    assert password_strength(pw) == expected


@pytest.mark.parametrize(
    "email, ok",
    [("giahieu@gmail.com", True), ("a.b+c@sub.domain.edu.au", True), ("no-at.com", False),
     ("two@@x.com", False), ("x@y", False), ("x @y.com", False), ("x@y.c", False)],
)
def test_is_valid_email(email, ok):
    assert is_valid_email(email) is ok


@pytest.mark.parametrize(
    "phone, ok",
    [("0912345678", True), ("+84 912 345 678", True), ("091.234.5678", True), ("0312-345-678", True),
     ("0212345678", False), ("091234567", False), ("09123456789", False), ("84912345678", False)],
)
def test_is_valid_vn_phone(phone, ok):
    assert is_valid_vn_phone(phone) is ok


def test_parse_student_email():
    assert parse_student_email("105565520@student.swin.edu.au") == {
        "student_id": "105565520", "domain": "student.swin.edu.au"}
    assert parse_student_email("hieu@student.swin.edu.au") is None
    assert parse_student_email("105565520@swin.edu.au") is None


def test_extract_unit_codes():
    text = "Enrolled in COS30082, INF10025 and cos40005. COS30082 again; XCOS300821 no."
    assert extract_unit_codes(text) == ["COS30082", "INF10025"]


def test_extract_hashtags():
    assert extract_hashtags("Love #Python and #ai_2026! #python again #") == ["python", "ai_2026"]


def test_redact_phones():
    assert redact_phones("Call 0912345678 or 0987654321, not 12345.") == "Call [PHONE] or [PHONE], not 12345."


@pytest.mark.parametrize("length", [8, 12, 30])
def test_generate_password(length):
    for _ in range(50):
        pw = generate_password(length)
        assert len(pw) == length
        assert any(c in string.ascii_lowercase for c in pw)
        assert any(c in string.ascii_uppercase for c in pw)
        assert any(c in string.digits for c in pw)
        assert any(c in SYMBOLS for c in pw)
        assert password_strength(pw) == (5, "strong")


def test_generate_password_is_random_and_validates():
    assert len({generate_password() for _ in range(20)}) == 20
    with pytest.raises(ValueError):
        generate_password(7)
