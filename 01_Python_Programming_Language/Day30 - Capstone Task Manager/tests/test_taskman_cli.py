from datetime import date

import pytest

from taskman.cli import build_parser, main


def test_parser():
    args = build_parser().parse_args(
        ["--db", "x.db", "add", "Essay", "--due", "2026-12-12", "--priority", "high", "--tag", "uni", "--tag", "ml"])
    assert (args.db, args.command, args.title, args.due, args.priority, args.tag) == (
        "x.db", "add", "Essay", date(2026, 12, 12), "high", ["uni", "ml"])
    assert build_parser().parse_args(["agenda"]).days == 7
    assert build_parser().parse_args(["stats"]).db == "tasks.db"
    with pytest.raises(SystemExit):
        build_parser().parse_args(["add", "x", "--priority", "urgent"])


def test_cli_flow(service, capsys):
    assert main(["add", "COS30082 Assignment 2", "--due", "2026-12-12", "--priority", "high",
                 "--tag", "uni", "--tag", "ml"], service=service) == 0
    assert main(["add", "Gym", "--tag", "health"], service=service) == 0
    assert main(["agenda", "--days", "7"], service=service) == 0
    assert main(["done", "1"], service=service) == 0
    assert main(["stats"], service=service) == 0
    assert main(["list", "--tag", "health"], service=service) == 0
    out = capsys.readouterr().out.splitlines()
    assert out[0] == "Added task #1: COS30082 Assignment 2"
    assert out[1] == "Added task #2: Gym"
    assert "COS30082 Assignment 2" in out[2] and "2026-12-12" in out[2] and "HIGH" in out[2]
    assert out[3] == "Completed task #1: COS30082 Assignment 2"
    assert out[4] == "total 2 | done 1 | todo 1 | overdue 0 | completion 50.0%"
    assert "Gym" in out[5] and len(out) == 6


def test_cli_errors(service, capsys):
    assert main(["done", "42"], service=service) == 1
    assert main(["add", "late", "--due", "2020-01-01"], service=service) == 1
    err = capsys.readouterr().err
    assert "Error: No task with id 42" in err
    assert "Error: Due date 2020-01-01 is in the past" in err


def test_cli_uses_db_file(tmp_path, capsys):
    db = str(tmp_path / "t.db")
    assert main(["--db", db, "add", "Persisted"]) == 0
    assert main(["--db", db, "list"]) == 0
    assert "Persisted" in capsys.readouterr().out
