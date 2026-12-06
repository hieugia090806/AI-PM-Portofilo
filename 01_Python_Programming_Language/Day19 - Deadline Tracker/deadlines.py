"""Day 19: Deadline Tracker (datetime). Fill in every TODO, then run: python -m pytest -v"""
from datetime import date, datetime, timedelta, timezone

DATE_FORMATS = ("%Y-%m-%d", "%d/%m/%Y", "%d-%m-%Y")


def parse_date(text):
    """Parse 'YYYY-MM-DD', 'DD/MM/YYYY' or 'DD-MM-YYYY' into a date. Else ValueError."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def days_until(deadline, today):
    """Return whole days from today to deadline (negative if past)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def status(deadline, today):
    """Return 'overdue', 'due today', 'due soon' (1-3 days) or 'upcoming'."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def humanize(days):
    """Return 'today', 'tomorrow', 'yesterday', 'in N days' or 'N days ago'."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def format_countdown(delta):
    """Format a non negative timedelta as 'Dd HHh MMm'."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def next_weekday(start, weekday):
    """Return the first date strictly after start that falls on weekday (0=Mon)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def add_business_days(start, days):
    """Add working days (Mon-Fri) to start."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def convert_timezone(dt, offset_hours):
    """Convert an aware datetime to a fixed UTC offset. Naive -> ValueError."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def sort_by_due(tasks):
    """Return a new list of task dicts sorted by 'due', then 'title'."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def main(today=None):
    today = today or date.today()
    tasks = [
        {"title": "COS40005 Final report", "due": parse_date("18/12/2026")},
        {"title": "INF10025 HD paper", "due": parse_date("2026-12-08")},
        {"title": "COS30082 Assignment 2", "due": parse_date("04-12-2026")},
    ]
    icons = {"overdue": "❗", "due today": "⚠️", "due soon": "🔥", "upcoming": "📅"}
    print(f"Today is {today.strftime('%a %d %b %Y')}")
    for t in sort_by_due(tasks):
        s = status(t["due"], today)
        when = humanize(days_until(t["due"], today))
        print(f"  {icons[s]} {s:<10} {t['title']:<24} {t['due'].strftime('%a %d %b %Y')}  ({when})")


if __name__ == "__main__":
    main(date(2026, 12, 6))
