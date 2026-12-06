"""Day 17: Inventory Manager (dataclasses + Enum). Fill in every TODO, then run: python -m pytest -v"""
from dataclasses import asdict, dataclass, field
from enum import Enum


class OutOfStockError(Exception):
    """Raised when selling more than the available quantity."""


class Category(Enum):
    ELECTRONICS = "electronics"
    FOOD = "food"
    CLOTHING = "clothing"
    OTHER = "other"


# TODO: turn Product into a dataclass with the fields described in README.md
class Product:
    pass


# TODO: a frozen dataclass StockMovement(sku: str, change: int, reason: str)
class StockMovement:
    pass


class Inventory:
    def __init__(self):
        self._products = {}   # SKU -> Product
        self.history = []     # list of StockMovement

    def add(self, product):
        # TODO
        raise NotImplementedError("TODO: implement this")

    def get(self, sku):
        # TODO: case insensitive
        raise NotImplementedError("TODO: implement this")

    def restock(self, sku, amount):
        # TODO
        raise NotImplementedError("TODO: implement this")

    def sell(self, sku, amount):
        # TODO
        raise NotImplementedError("TODO: implement this")

    pass

    def low_stock(self, threshold=5):
        # TODO
        raise NotImplementedError("TODO: implement this")

    def total_value(self):
        # TODO
        raise NotImplementedError("TODO: implement this")

    def value_by_category(self):
        # TODO
        raise NotImplementedError("TODO: implement this")

    def to_records(self):
        # TODO: asdict + category value
        raise NotImplementedError("TODO: implement this")


if __name__ == "__main__":
    inv = Inventory()
    inv.add(Product("kb-01", "Keyboard", 450_000, quantity=10, category=Category.ELECTRONICS))
    inv.add(Product("cf-01", "Coffee beans", 180_000, quantity=4, category="food", tags=["arabica"]))
    inv.sell("KB-01", 8)
    print(inv.low_stock())
    print(inv.history)
    print(f"Total value: {inv.total_value():,} VND")
