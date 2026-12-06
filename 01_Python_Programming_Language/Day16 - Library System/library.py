"""Day 16: Library System (inheritance, polymorphism, dunder methods).

Fill in every TODO, then run: python -m pytest -v
"""
from abc import ABC, abstractmethod
from datetime import date, timedelta


class LibraryItem(ABC):
    late_fee_per_day = 0.0

    def __init__(self, item_id, title, year):
        # TODO: store item_id, title, year; borrower and due_date start as None
        raise NotImplementedError("TODO: implement this")

    # TODO: abstract property loan_days (see README hint)
    pass

    @property
    def is_available(self):
        # TODO
        raise NotImplementedError("TODO: implement this")

    def __eq__(self, other):
        # TODO: compare item_id; return NotImplemented for non LibraryItem objects
        raise NotImplementedError("TODO: implement this")

    def __hash__(self):
        return hash(self.item_id)

    def __lt__(self, other):
        # TODO: compare titles
        raise NotImplementedError("TODO: implement this")

    def __repr__(self):
        # TODO: "Book('B1', 'Clean Code')"
        raise NotImplementedError("TODO: implement this")


class Book(LibraryItem):
    # TODO: late fee 0.5, loan 21 days, extra attribute author (use super().__init__)
    pass


class Dvd(LibraryItem):
    # TODO: late fee 1.0, loan 7 days, extra attribute minutes
    pass


class Magazine(LibraryItem):
    # TODO: loan 0 days (cannot be borrowed), extra attribute issue
    pass


class Library:
    def __init__(self):
        self._items = {}  # item_id -> item, in the order they were added

    def add(self, item):
        # TODO: duplicate id -> ValueError
        raise NotImplementedError("TODO: implement this")

    def __len__(self):
        # TODO
        raise NotImplementedError("TODO: implement this")

    def __contains__(self, item_or_id):
        # TODO: accept a LibraryItem or an id string
        raise NotImplementedError("TODO: implement this")

    def __iter__(self):
        # TODO
        raise NotImplementedError("TODO: implement this")

    def checkout(self, item_id, member, today):
        """Lend an item; return its due date."""
        # TODO
        raise NotImplementedError("TODO: implement this")

    def return_item(self, item_id, returned_on):
        """Take an item back; return the late fee."""
        # TODO
        raise NotImplementedError("TODO: implement this")

    def search(self, keyword):
        # TODO: case insensitive, sorted by title
        raise NotImplementedError("TODO: implement this")

    def count_by_type(self):
        # TODO: {"Book": n, "Dvd": n, ...}
        raise NotImplementedError("TODO: implement this")


if __name__ == "__main__":
    lib = Library()
    lib.add(Book("B1", "Clean Code", 2008, author="Robert Martin"))
    lib.add(Book("B2", "Fluent Python", 2022, author="Luciano Ramalho"))
    lib.add(Dvd("D1", "The Social Network", 2010, minutes=120))
    lib.add(Magazine("M1", "Python Weekly", 2026, issue=48))
    print(len(lib), "items:", list(lib))
    print("Due:", lib.checkout("B1", "Hieu", today=date(2026, 12, 1)))
    print("Fee:", lib.return_item("B1", returned_on=date(2026, 12, 25)))
    print(lib.count_by_type())
