"""Tests for Day22 - Window Functions Analytics. Run: python -m pytest -v   (from this folder or the top folder)"""
import pytest

from sqlcheck import assert_query, expected_for

EXPECTED = expected_for(__file__)


@pytest.mark.parametrize("name", list(EXPECTED))
def test_query(name):
    assert_query(__file__, name)
