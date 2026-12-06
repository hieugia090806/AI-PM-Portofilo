"""Tests for Day 02. Run: python -m pytest -v"""
from bill_splitter import aud_to_vnd, calculate_tip, make_change, seconds_to_hms, split_bill


def test_calculate_tip():
    assert calculate_tip(120, 10) == 12.0
    assert calculate_tip(99.99, 15) == 15.0
    assert calculate_tip(50, 0) == 0


def test_split_bill_default_no_tip():
    assert split_bill(100, 4) == 25.0


def test_split_bill_with_tip():
    assert split_bill(120, 4, 10) == 33.0
    assert split_bill(100, 3) == 33.33


def test_aud_to_vnd():
    assert aud_to_vnd(33) == 544500
    assert aud_to_vnd(1, rate=17000) == 17000
    assert isinstance(aud_to_vnd(1.5), int)


def test_make_change():
    assert make_change(544500) == (1, 0, 0, 0, 2, 0, 4500)
    assert make_change(880000) == (1, 1, 1, 1, 1, 1, 0)
    assert make_change(9999) == (0, 0, 0, 0, 0, 0, 9999)


def test_seconds_to_hms():
    assert seconds_to_hms(3725) == "01:02:05"
    assert seconds_to_hms(0) == "00:00:00"
    assert seconds_to_hms(86399) == "23:59:59"
