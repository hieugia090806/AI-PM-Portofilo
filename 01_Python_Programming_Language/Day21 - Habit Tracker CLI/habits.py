"""Day 21: Habit Tracker CLI (argparse). Fill in every TODO, then run: python -m pytest -v"""
import argparse
import json
import sys
from datetime import date, timedelta
from pathlib import Path


def load_data(path):
    """Return the habits dict from a JSON file (missing file -> {})."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def save_data(data, path):
    """Save the habits dict as JSON (indent=2)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def normalise(name):
    """'  Read   20 Pages ' -> 'read 20 pages'"""
    # TODO
    raise NotImplementedError("TODO: implement this")


def add_habit(data, name):
    # TODO
    raise NotImplementedError("TODO: implement this")


def check_in(data, name, day):
    """Record day (a date) for the habit. Return False if it was already recorded."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def current_streak(dates, today):
    """Consecutive days ending today (or yesterday if today is not checked yet)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def longest_streak(dates):
    # TODO
    raise NotImplementedError("TODO: implement this")


def build_parser():
    """Return the ArgumentParser with sub-commands add, check, list, streak."""
    parser = argparse.ArgumentParser(prog="habits", description="Track your daily habits.")
    # TODO 1: parser.add_argument("--file", default="habits.json", ...)
    # TODO 2: sub = parser.add_subparsers(dest="command", required=True)
    # TODO 3: add, check (with --date, type=date.fromisoformat), list, streak
    pass
    return parser


def main(argv=None, today=None):
    """Run the CLI. Return an exit code (0 ok, 1 error)."""
    args = build_parser().parse_args(argv)
    today = today or date.today()
    # TODO: load data, dispatch on args.command, save when changed, handle errors
    raise NotImplementedError("TODO: implement this")


if __name__ == "__main__":
    sys.exit(main())
