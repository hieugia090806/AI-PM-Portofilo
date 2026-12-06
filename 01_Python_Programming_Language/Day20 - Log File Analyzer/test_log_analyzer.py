"""Tests for Day 20. Run: python -m pytest -v"""
from collections import Counter
from datetime import datetime
from pathlib import Path

import pytest

from log_analyzer import (
    count_by_level,
    errors_per_hour,
    parse_file,
    parse_line,
    slowest_endpoints,
    status_classes,
    top_ips,
    write_report,
)

SAMPLE_LOG = Path(__file__).parent / "data" / "server.log"

LINES = [
    "2026-12-06 13:05:00 [INFO] 10.0.0.5 GET /api/users 200 0.1",
    "2026-12-06 13:10:00 [ERROR] 10.0.0.7 GET /api/grades 500 1.5",
    "2026-12-06 14:00:01 [ERROR] 10.0.0.5 POST /api/login 503 0.3",
    "2026-12-06 14:30:00 [WARNING] 10.0.0.9 GET /api/users 404 0.2",
    "2026-12-06 14:31:00 [INFO] 10.0.0.7 GET /api/grades 200 0.5",
]


@pytest.fixture
def records():
    return [parse_line(line) for line in LINES]


def test_parse_line():
    r = parse_line("2026-12-06 13:05:00 [INFO] 10.0.0.5 GET /api/users 200 0.123\n")
    assert r == {
        "timestamp": datetime(2026, 12, 6, 13, 5, 0), "level": "INFO", "ip": "10.0.0.5",
        "method": "GET", "path": "/api/users", "status": 200, "duration": 0.123,
    }


@pytest.mark.parametrize(
    "bad",
    ["garbage", "", "2026-12-06 13:05:00 INFO 10.0.0.5 GET /x 200 0.1",
     "2026-12-06 13:05:00 [INFO] 10.0.0.5 GET /x 2000 0.1", "2026-12-06 13:05 [INFO] 1.1.1.1 GET /x 200 1"],
)
def test_parse_line_rejects(bad):
    assert parse_line(bad) is None


def test_parse_sample_file():
    records, bad = parse_file(SAMPLE_LOG)
    assert len(records) == 60
    assert bad == 2


def test_count_by_level(records):
    assert count_by_level(records) == Counter({"INFO": 2, "ERROR": 2, "WARNING": 1})


def test_status_classes(records):
    assert status_classes(records) == {"2xx": 2, "4xx": 1, "5xx": 2}
    assert list(status_classes(records)) == ["2xx", "4xx", "5xx"]


def test_errors_per_hour(records):
    assert errors_per_hour(records) == {"13:00": 1, "14:00": 1}


def test_top_ips(records):
    assert top_ips(records) == [("10.0.0.5", 2), ("10.0.0.7", 2), ("10.0.0.9", 1)]
    assert top_ips(records, n=1) == [("10.0.0.5", 2)]


def test_slowest_endpoints(records):
    assert slowest_endpoints(records) == [("/api/grades", 1.0), ("/api/login", 0.3), ("/api/users", 0.15)]


def test_write_report(tmp_path, records):
    out = tmp_path / "report.txt"
    write_report(records, 4, out)
    text = out.read_text(encoding="utf-8")
    assert text.startswith("Parsed 5 records (4 bad lines skipped)")
    for prefix in ["Levels", "Statuses", "Top IPs", "Slowest"]:
        assert any(line.startswith(prefix) for line in text.splitlines()), prefix
