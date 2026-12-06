"""Tests for Day 19. Run: python -m pytest -v"""
from datetime import date, datetime, timedelta, timezone

import pytest

from deadlines import (
    add_business_days,
    convert_timezone,
    days_until,
    format_countdown,
    humanize,
    next_weekday,
    parse_date,
    sort_by_due,
    status,
)

TODAY = date(2026, 12, 6)  # a Sunday


@pytest.mark.parametrize("text", ["2026-12-25", "25/12/2026", " 25-12-2026 "])
def test_parse_date_formats(text):
    assert parse_date(text) == date(2026, 12, 25)


@pytest.mark.parametrize("bad", ["2026/12/25", "31/02/2026", "tomorrow", ""])
def test_parse_date_invalid(bad):
    with pytest.raises(ValueError):
        parse_date(bad)


def test_days_until():
    assert days_until(date(2026, 12, 8), TODAY) == 2
    assert days_until(date(2026, 12, 4), TODAY) == -2
    assert days_until(date(2027, 1, 1), TODAY) == 26


@pytest.mark.parametrize(
    "due, expected",
    [(date(2026, 12, 5), "overdue"), (TODAY, "due today"), (date(2026, 12, 7), "due soon"),
     (date(2026, 12, 9), "due soon"), (date(2026, 12, 10), "upcoming")],
)
def test_status(due, expected):
    assert status(due, TODAY) == expected


@pytest.mark.parametrize(
    "days, text", [(0, "today"), (1, "tomorrow"), (-1, "yesterday"), (5, "in 5 days"), (-12, "12 days ago")]
)
def test_humanize(days, text):
    assert humanize(days) == text


def test_format_countdown():
    assert format_countdown(timedelta(days=2, hours=3, minutes=15, seconds=59)) == "2d 03h 15m"
    assert format_countdown(timedelta(0)) == "0d 00h 00m"
    with pytest.raises(ValueError):
        format_countdown(timedelta(hours=-1))


def test_next_weekday():
    assert next_weekday(TODAY, 0) == date(2026, 12, 7)     # next Monday
    assert next_weekday(TODAY, 6) == date(2026, 12, 13)    # strictly after: next Sunday
    assert next_weekday(date(2026, 12, 31), 4) == date(2027, 1, 1)


def test_add_business_days():
    friday = date(2026, 12, 4)
    assert add_business_days(friday, 1) == date(2026, 12, 7)
    assert add_business_days(friday, 5) == date(2026, 12, 11)
    assert add_business_days(TODAY, 1) == date(2026, 12, 7)
    assert add_business_days(friday, 0) == friday


def test_convert_timezone():
    melbourne = timezone(timedelta(hours=11))
    dt = datetime(2026, 12, 6, 23, 59, tzinfo=melbourne)
    hcm = convert_timezone(dt, 7)
    assert (hcm.day, hcm.hour, hcm.minute) == (6, 19, 59)
    assert hcm.utcoffset() == timedelta(hours=7)
    assert hcm == dt                       # same moment in time


def test_convert_timezone_naive():
    with pytest.raises(ValueError):
        convert_timezone(datetime(2026, 1, 1), 7)


def test_sort_by_due():
    tasks = [{"title": "b", "due": date(2026, 12, 8)}, {"title": "c", "due": date(2026, 12, 1)},
             {"title": "a", "due": date(2026, 12, 8)}]
    original = list(tasks)
    assert [t["title"] for t in sort_by_due(tasks)] == ["c", "a", "b"]
    assert tasks == original
