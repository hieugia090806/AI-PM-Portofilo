"""Tests for Day 08. Run: python -m pytest -v"""
import pytest

from expense_tracker import (
    add_expense,
    category_percentages,
    create_expense,
    filter_by_category,
    search_notes,
    top_n_expenses,
    total_by_category,
    total_spent,
    unique_categories,
)


@pytest.fixture
def expenses():
    # A fixture gives every test a fresh copy of the same sample data (more on Day 27)
    return [
        {"amount": 45000.0, "category": "food", "note": "Banh mi"},
        {"amount": 120000.0, "category": "transport", "note": "Grab to campus"},
        {"amount": 80000.0, "category": "food", "note": "Pho with friends"},
        {"amount": 15000.0, "category": "drinks", "note": "Tra da"},
    ]


def test_create_expense_normalises():
    e = create_expense(50000, "  Food ", "Lunch")
    assert e == {"amount": 50000.0, "category": "food", "note": "Lunch"}
    assert isinstance(e["amount"], float)


def test_create_expense_default_note():
    assert create_expense(1, "x")["note"] == ""


@pytest.mark.parametrize("amount, category", [(0, "food"), (-5, "food"), (10, "   ")])
def test_create_expense_invalid(amount, category):
    with pytest.raises(ValueError):
        create_expense(amount, category)


def test_add_expense_in_place():
    data = []
    result = add_expense(data, create_expense(10, "food"))
    assert result is None
    assert len(data) == 1


def test_total_spent(expenses):
    assert total_spent(expenses) == 260000.0
    assert total_spent([]) == 0


def test_total_by_category(expenses):
    assert total_by_category(expenses) == {"food": 125000.0, "transport": 120000.0, "drinks": 15000.0}


def test_filter_by_category(expenses):
    result = filter_by_category(expenses, "FOOD")
    assert [e["note"] for e in result] == ["Banh mi", "Pho with friends"]
    assert filter_by_category(expenses, "rent") == []


def test_unique_categories(expenses):
    assert unique_categories(expenses) == {"food", "transport", "drinks"}


def test_top_n_expenses(expenses):
    top = top_n_expenses(expenses)
    assert [e["amount"] for e in top] == [120000.0, 80000.0, 45000.0]
    assert len(top_n_expenses(expenses, n=1)) == 1


def test_top_n_does_not_modify_original(expenses):
    before = list(expenses)
    top_n_expenses(expenses)
    assert expenses == before


def test_category_percentages(expenses):
    assert category_percentages(expenses) == {"food": 48.1, "transport": 46.2, "drinks": 5.8}
    assert category_percentages([]) == {}


def test_search_notes(expenses):
    assert [e["note"] for e in search_notes(expenses, "PHO")] == ["Pho with friends"]
    assert search_notes(expenses, "pizza") == []
