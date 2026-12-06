"""Tests for Day 25. Run: python -m pytest -v"""
import os
import time

import pytest

from contexts import Suppress, Timer, Transaction, atomic_write, read_all, temp_env, working_directory


def test_timer():
    with Timer() as t:
        assert t.elapsed is None
        time.sleep(0.05)
    assert t.elapsed >= 0.04


def test_timer_does_not_swallow():
    t = Timer()
    with pytest.raises(KeyError):
        with t:
            raise KeyError("x")
    assert t.elapsed is not None


def test_suppress():
    with Suppress(ZeroDivisionError, KeyError) as s:
        {}["missing"]
    assert isinstance(s.error, KeyError)
    with Suppress(ValueError) as ok:
        pass
    assert ok.error is None
    with pytest.raises(TypeError):
        with Suppress(ValueError):
            raise TypeError("not suppressed")


def test_working_directory(tmp_path):
    start = os.getcwd()
    with working_directory(tmp_path):
        assert os.path.samefile(os.getcwd(), tmp_path)
    assert os.getcwd() == start
    with pytest.raises(RuntimeError):
        with working_directory(tmp_path):
            raise RuntimeError
    assert os.getcwd() == start


def test_atomic_write_success(tmp_path):
    target = tmp_path / "config.json"
    target.write_text("old", encoding="utf-8")
    with atomic_write(target) as f:
        f.write("new content ✓")
        assert target.read_text(encoding="utf-8") == "old"     # not replaced yet
    assert target.read_text(encoding="utf-8") == "new content ✓"
    assert list(tmp_path.iterdir()) == [target]                # no temp files left


def test_atomic_write_failure_keeps_old_file(tmp_path):
    target = tmp_path / "config.json"
    target.write_text("old", encoding="utf-8")
    with pytest.raises(ValueError):
        with atomic_write(target) as f:
            f.write("half written")
            raise ValueError("crash")
    assert target.read_text(encoding="utf-8") == "old"
    assert list(tmp_path.iterdir()) == [target]


def test_temp_env():
    os.environ["DAY25_EXISTING"] = "before"
    os.environ.pop("DAY25_NEW", None)
    with temp_env(DAY25_EXISTING="inside", DAY25_NEW=42):
        assert os.environ["DAY25_EXISTING"] == "inside"
        assert os.environ["DAY25_NEW"] == "42"
    assert os.environ["DAY25_EXISTING"] == "before"
    assert "DAY25_NEW" not in os.environ
    del os.environ["DAY25_EXISTING"]


class PaymentFailed(Exception):
    pass


def test_transaction_rollback_in_place():
    account = {"balance": 500, "history": ["open"]}
    same_object = account
    with pytest.raises(PaymentFailed):
        with Transaction(account) as acc:
            acc["balance"] -= 100
            acc["history"].append("withdraw")
            acc["flag"] = True
            raise PaymentFailed("payment failed")
    assert account is same_object
    assert account == {"balance": 500, "history": ["open"]}


def test_transaction_commit():
    data = {"n": 1}
    with Transaction(data) as d:
        d["n"] = 2
    assert data == {"n": 2}


def test_read_all(tmp_path):
    paths = []
    for i in range(3):
        p = tmp_path / f"{i}.txt"
        p.write_text(f"file {i}", encoding="utf-8")
        paths.append(p)
    assert read_all(paths) == ["file 0", "file 1", "file 2"]
    assert read_all([]) == []
