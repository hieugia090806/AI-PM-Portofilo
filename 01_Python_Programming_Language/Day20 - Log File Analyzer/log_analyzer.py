"""Day 20: Log File Analyzer. Fill in every TODO, then run: python -m pytest -v"""
import re
from collections import Counter
from datetime import datetime
from pathlib import Path

# TODO: complete the pattern with named groups:
#   timestamp, level, ip, method, path, status, duration
LINE_RE = re.compile(r"TODO")


def parse_line(line):
    """Return a record dict for a valid line, else None."""
    # TODO: LINE_RE.fullmatch(line.strip()); convert timestamp, status, duration
    raise NotImplementedError("TODO: implement this")


def parse_file(path):
    """Return (records, bad_count). Blank lines are ignored."""
    records, bad = [], 0
    # TODO: open with encoding="utf-8" and loop over the file object line by line
    pass
    return records, bad


def count_by_level(records):
    # TODO
    raise NotImplementedError("TODO: implement this")


def status_classes(records):
    # TODO
    raise NotImplementedError("TODO: implement this")


def errors_per_hour(records):
    # TODO
    raise NotImplementedError("TODO: implement this")


def top_ips(records, n=3):
    # TODO
    raise NotImplementedError("TODO: implement this")


def slowest_endpoints(records, n=3):
    # TODO
    raise NotImplementedError("TODO: implement this")


def write_report(records, bad_count, path):
    """Write a summary to a text file. Must contain lines starting with
    'Parsed', 'Levels', 'Statuses', 'Top IPs' and 'Slowest'."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def main():
    here = Path(__file__).parent
    records, bad = parse_file(here / "data" / "server.log")
    report = here / "data" / "report.txt"
    write_report(records, bad, report)
    print(report.read_text(encoding="utf-8"))


if __name__ == "__main__":
    main()
