"""Tests for Day 16. Run: python -m pytest -v"""
from datetime import date

import pytest

from library import Book, Dvd, Library, LibraryItem, Magazine


@pytest.fixture
def lib():
    library = Library()
    library.add(Book("B1", "Clean Code", 2008, author="Robert Martin"))
    library.add(Dvd("D1", "Arrival", 2016, minutes=116))
    library.add(Book("B2", "Fluent Python", 2022, author="Luciano Ramalho"))
    library.add(Magazine("M1", "Python Weekly", 2026, issue=48))
    return library


def test_cannot_create_abstract_item():
    with pytest.raises(TypeError):
        LibraryItem("X", "x", 2000)


def test_subclasses():
    b = Book("B1", "Clean Code", 2008, author="Robert Martin")
    assert isinstance(b, LibraryItem)
    assert b.author == "Robert Martin" and b.year == 2008
    assert b.is_available and b.borrower is None and b.due_date is None


def test_polymorphic_loan_rules():
    items = [Book("1", "a", 1, "x"), Dvd("2", "b", 1, 90), Magazine("3", "c", 1, 1)]
    assert [i.loan_days for i in items] == [21, 7, 0]
    assert [i.late_fee_per_day for i in items] == [0.5, 1.0, 0.0]


def test_equality_and_sorting():
    a = Book("B1", "Zebra", 2000, "x")
    assert a == Book("B1", "Different title", 1999, "y")
    assert a != Book("B9", "Zebra", 2000, "x")
    assert a != "B1"
    titles = [i.title for i in sorted([a, Dvd("D", "Apple", 1, 1), Book("C", "Mango", 1, "z")])]
    assert titles == ["Apple", "Mango", "Zebra"]


def test_repr():
    assert repr(Book("B1", "Clean Code", 2008, "x")) == "Book('B1', 'Clean Code')"
    assert repr(Dvd("D1", "Arrival", 2016, 116)) == "Dvd('D1', 'Arrival')"


def test_len_contains_iter(lib):
    assert len(lib) == 4
    assert "B1" in lib and "ZZZ" not in lib
    assert Book("B2", "?", 0, "?") in lib
    assert [i.item_id for i in lib] == ["B1", "D1", "B2", "M1"]


def test_add_duplicate(lib):
    with pytest.raises(ValueError):
        lib.add(Dvd("B1", "dup", 2000, 1))


def test_checkout_and_return_on_time(lib):
    due = lib.checkout("B1", "Hieu", today=date(2026, 12, 1))
    assert due == date(2026, 12, 22)
    assert "B1" in lib and not next(i for i in lib if i.item_id == "B1").is_available
    assert lib.return_item("B1", returned_on=date(2026, 12, 20)) == 0


def test_late_fees(lib):
    lib.checkout("B1", "Hieu", today=date(2026, 12, 1))
    assert lib.return_item("B1", returned_on=date(2026, 12, 25)) == 1.5
    lib.checkout("D1", "An", today=date(2026, 12, 1))
    assert lib.return_item("D1", returned_on=date(2026, 12, 10)) == 2.0


def test_checkout_errors(lib):
    with pytest.raises(KeyError):
        lib.checkout("NOPE", "x", date(2026, 1, 1))
    with pytest.raises(ValueError):
        lib.checkout("M1", "x", date(2026, 1, 1))       # magazines cannot be borrowed
    lib.checkout("B2", "x", date(2026, 1, 1))
    with pytest.raises(ValueError):
        lib.checkout("B2", "y", date(2026, 1, 2))       # already borrowed


def test_return_not_borrowed(lib):
    with pytest.raises(ValueError):
        lib.return_item("B1", date(2026, 1, 1))


def test_search(lib):
    assert [i.item_id for i in lib.search("PYTHON")] == ["B2", "M1"]
    assert lib.search("xyz") == []


def test_count_by_type(lib):
    assert lib.count_by_type() == {"Book": 2, "Dvd": 1, "Magazine": 1}
