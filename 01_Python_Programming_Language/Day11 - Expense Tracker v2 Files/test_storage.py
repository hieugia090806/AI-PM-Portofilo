"""Tests for Day 11. Run: python -m pytest -v"""
from pathlib import Path

import pytest

from storage import append_csv, backup, load_csv, load_json, save_csv, save_json, write_report

SAMPLE = [
    {"amount": 45000.0, "category": "food", "note": "Bánh mì"},
    {"amount": 120000.0, "category": "transport", "note": "Grab, to campus"},
]


def test_csv_round_trip(tmp_path):
    path = tmp_path / "sub" / "expenses.csv"          # the sub folder does not exist yet
    save_csv(SAMPLE, path)
    assert path.read_text(encoding="utf-8").splitlines()[0] == "amount,category,note"
    loaded, bad = load_csv(path)
    assert loaded == SAMPLE
    assert bad == []


def test_load_csv_missing_file(tmp_path):
    assert load_csv(tmp_path / "nope.csv") == ([], [])


def test_load_csv_skips_bad_rows():
    sample = Path(__file__).parent / "sample_data" / "expenses.csv"
    expenses, bad = load_csv(sample)
    assert len(expenses) == 4
    assert bad == [4, 7]
    assert all(isinstance(e["amount"], float) for e in expenses)


def test_json_round_trip_keeps_unicode(tmp_path):
    path = tmp_path / "e.json"
    save_json(SAMPLE, path)
    assert "Bánh mì" in path.read_text(encoding="utf-8")   # not á...
    assert load_json(path) == SAMPLE


def test_load_json_missing(tmp_path):
    assert load_json(tmp_path / "missing.json") == []


def test_append_csv_writes_header_once(tmp_path):
    path = tmp_path / "log.csv"
    append_csv(SAMPLE[0], path)
    append_csv(SAMPLE[1], path)
    lines = path.read_text(encoding="utf-8").splitlines()
    assert lines[0] == "amount,category,note"
    assert len(lines) == 3
    assert load_csv(path)[0] == SAMPLE


def test_backup(tmp_path):
    path = tmp_path / "expenses.json"
    save_json(SAMPLE, path)
    new = backup(path)
    assert new == tmp_path / "expenses.json.bak"
    assert new.read_bytes() == path.read_bytes()


def test_backup_missing(tmp_path):
    with pytest.raises(FileNotFoundError):
        backup(tmp_path / "ghost.json")


def test_write_report(tmp_path):
    data = SAMPLE + [{"amount": 80000.0, "category": "food", "note": "Pho"}]
    path = tmp_path / "report.txt"
    write_report(data, path)
    lines = path.read_text(encoding="utf-8").splitlines()
    assert lines == [
        "food             125,000",
        "transport        120,000",
        "TOTAL            245,000",
    ]
