"""Tests for Day 21. Run: python -m pytest -v"""
from datetime import date

import pytest

from habits import (
    add_habit,
    build_parser,
    check_in,
    current_streak,
    load_data,
    longest_streak,
    main,
    normalise,
    save_data,
)

TODAY = date(2026, 12, 6)


def test_load_and_save(tmp_path):
    path = tmp_path / "h.json"
    assert load_data(path) == {}
    save_data({"run": ["2026-12-01"]}, path)
    assert load_data(path) == {"run": ["2026-12-01"]}


def test_normalise():
    assert normalise("  Read   20 Pages ") == "read 20 pages"


def test_add_habit():
    data = {}
    add_habit(data, " Drink Water ")
    assert data == {"drink water": []}
    with pytest.raises(ValueError):
        add_habit(data, "drink   water")


def test_check_in():
    data = {"run": []}
    assert check_in(data, "Run", date(2026, 12, 6)) is True
    assert check_in(data, "run", date(2026, 12, 4)) is True
    assert check_in(data, "run", date(2026, 12, 6)) is False
    assert data["run"] == ["2026-12-04", "2026-12-06"]
    with pytest.raises(KeyError):
        check_in(data, "swim", TODAY)


@pytest.mark.parametrize(
    "dates, expected",
    [([], 0), (["2026-12-06"], 1), (["2026-12-04", "2026-12-05", "2026-12-06"], 3),
     (["2026-12-04", "2026-12-05"], 2),                  # today not checked yet: count to yesterday
     (["2026-12-03", "2026-12-04"], 0),                  # broken yesterday
     (["2026-12-01", "2026-12-05", "2026-12-06"], 2)],
)
def test_current_streak(dates, expected):
    assert current_streak(dates, TODAY) == expected


def test_longest_streak():
    assert longest_streak([]) == 0
    assert longest_streak(["2026-11-30", "2026-12-01", "2026-12-02", "2026-12-05", "2026-12-06"]) == 3
    assert longest_streak(["2026-12-06", "2026-12-05"]) == 2


def test_parser():
    args = build_parser().parse_args(["--file", "x.json", "check", "run", "--date", "2026-12-01"])
    assert (args.file, args.command, args.name, args.date) == ("x.json", "check", "run", date(2026, 12, 1))
    assert build_parser().parse_args(["list"]).file == "habits.json"


def test_parser_rejects_bad_input():
    with pytest.raises(SystemExit):
        build_parser().parse_args([])                       # a command is required
    with pytest.raises(SystemExit):
        build_parser().parse_args(["check", "run", "--date", "06/12/2026"])


def test_cli_end_to_end(tmp_path, capsys):
    f = str(tmp_path / "habits.json")
    assert main(["--file", f, "add", "Read 20 pages"], today=TODAY) == 0
    assert main(["--file", f, "check", "read 20 pages"], today=TODAY) == 0
    assert main(["--file", f, "check", "read 20 pages", "--date", "2026-12-05"], today=TODAY) == 0
    assert main(["--file", f, "list"], today=TODAY) == 0
    out = capsys.readouterr().out
    assert "Added habit 'read 20 pages'." in out
    assert "Checked in 'read 20 pages' for 2026-12-06." in out
    assert "streak 2" in out
    assert load_data(f) == {"read 20 pages": ["2026-12-05", "2026-12-06"]}


def test_cli_errors_go_to_stderr(tmp_path, capsys):
    f = str(tmp_path / "habits.json")
    assert main(["--file", f, "check", "ghost"], today=TODAY) == 1
    captured = capsys.readouterr()
    assert "Error: Unknown habit 'ghost'" in captured.err
    assert captured.out == ""
    main(["--file", f, "add", "x"], today=TODAY)
    assert main(["--file", f, "add", "X"], today=TODAY) == 1
