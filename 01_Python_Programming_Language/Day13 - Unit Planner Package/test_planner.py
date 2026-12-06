"""Tests for Day 13. Run: python -m pytest -v"""
import pytest

import planner
from planner import codes, plan


@pytest.mark.parametrize(
    "code, expected",
    [("COS30082", True), ("INF10025", True), ("cos30082", False), ("COS3008", False),
     ("CO530082", False), ("COS3008A", False), ("", False)],
)
def test_is_valid_code(code, expected):
    assert codes.is_valid_code(code) is expected


def test_split_code():
    assert codes.split_code("COS30082") == ("COS", "30082")
    with pytest.raises(ValueError):
        codes.split_code("hello")


def test_unit_level():
    assert codes.unit_level("COS30082") == 3
    assert codes.unit_level("INF10025") == 1


def test_missing_prerequisites():
    assert plan.missing_prerequisites("COS30082", set()) == ["COS20007", "INF10025"]
    assert plan.missing_prerequisites("COS30082", {"INF10025"}) == ["COS20007"]
    assert plan.missing_prerequisites("COS10009", set()) == []
    with pytest.raises(KeyError):
        plan.missing_prerequisites("XYZ99999", set())


def test_can_enrol():
    done = {"COS10009", "COS20007", "INF10025"}
    assert plan.can_enrol("COS30082", done) is True
    assert plan.can_enrol("COS40005", done) is False
    assert plan.can_enrol("INF10025", done) is False      # already completed


def test_total_credit_points():
    assert plan.total_credit_points({"COS10009", "INF10025"}) == 25.0
    assert plan.total_credit_points(set()) == 0


def test_units_by_level():
    result = plan.units_by_level(["COS30082", "INF10025", "COS10009", "COS40005"])
    assert result == {1: ["COS10009", "INF10025"], 3: ["COS30082"], 4: ["COS40005"]}
    assert list(result) == [1, 3, 4]


def test_package_re_exports():
    for name in ["is_valid_code", "unit_level", "can_enrol", "missing_prerequisites", "total_credit_points"]:
        assert hasattr(planner, name), f"planner/__init__.py should export {name}"
        assert name in planner.__all__
    assert planner.can_enrol is plan.can_enrol


def test_plan_uses_relative_imports():
    source = (plan.__file__)
    with open(source, encoding="utf-8") as f:
        text = f.read()
    assert "from .catalog import" in text and "from .codes import" in text
