"""Tests for Day 17. Run: python -m pytest -v"""
import dataclasses

import pytest

from inventory import Category, Inventory, OutOfStockError, Product, StockMovement


def test_product_is_a_dataclass():
    assert dataclasses.is_dataclass(Product)
    names = [f.name for f in dataclasses.fields(Product)]
    assert names == ["sku", "name", "price", "quantity", "category", "tags"]


def test_product_defaults_and_normalising():
    p = Product(" kb-01 ", "Keyboard", 450_000)
    assert p.sku == "KB-01"
    assert p.quantity == 0
    assert p.category is Category.OTHER
    assert p.tags == []


def test_tags_are_not_shared():
    a, b = Product("A", "a", 1), Product("B", "b", 1)
    a.tags.append("x")
    assert b.tags == []


def test_category_from_string():
    assert Product("X", "x", 1, category="food").category is Category.FOOD
    with pytest.raises(ValueError):
        Product("X", "x", 1, category="weapons")


@pytest.mark.parametrize("price, qty", [(-1, 0), (1, -1)])
def test_product_validation(price, qty):
    with pytest.raises(ValueError):
        Product("X", "x", price, qty)


def test_total_value_and_equality():
    p = Product("X", "x", 1000, 3)
    assert p.total_value == 3000
    assert p == Product("x", "x", 1000, 3)       # dataclass __eq__ compares fields


def test_stock_movement_is_frozen():
    m = StockMovement("X", 5, "restock")
    with pytest.raises(dataclasses.FrozenInstanceError):
        m.change = 99


@pytest.fixture
def inv():
    inventory = Inventory()
    inventory.add(Product("KB-01", "Keyboard", 450_000, 10, Category.ELECTRONICS))
    inventory.add(Product("CF-01", "Coffee", 180_000, 4, Category.FOOD))
    inventory.add(Product("TS-01", "T-shirt", 150_000, 0, Category.CLOTHING))
    return inventory


def test_add_records_initial_stock(inv):
    assert inv.history == [StockMovement("KB-01", 10, "initial"), StockMovement("CF-01", 4, "initial")]
    with pytest.raises(ValueError):
        inv.add(Product("kb-01", "dup", 1))


def test_get(inv):
    assert inv.get("kb-01").name == "Keyboard"
    with pytest.raises(KeyError):
        inv.get("nope")


def test_restock_and_sell(inv):
    inv.restock("ts-01", 20)
    inv.sell("TS-01", 5)
    assert inv.get("TS-01").quantity == 15
    assert inv.history[-2:] == [StockMovement("TS-01", 20, "restock"), StockMovement("TS-01", -5, "sale")]


def test_sell_errors(inv):
    with pytest.raises(OutOfStockError):
        inv.sell("CF-01", 5)
    assert inv.get("CF-01").quantity == 4
    with pytest.raises(ValueError):
        inv.restock("CF-01", 0)
    with pytest.raises(ValueError):
        inv.sell("CF-01", -1)


def test_low_stock(inv):
    assert [p.sku for p in inv.low_stock()] == ["TS-01", "CF-01"]
    assert [p.sku for p in inv.low_stock(threshold=1)] == ["TS-01"]


def test_values(inv):
    assert inv.total_value() == 450_000 * 10 + 180_000 * 4
    assert inv.value_by_category() == {
        Category.ELECTRONICS: 4_500_000,
        Category.FOOD: 720_000,
        Category.CLOTHING: 0,
    }


def test_to_records(inv):
    records = inv.to_records()
    assert records[1] == {"sku": "CF-01", "name": "Coffee", "price": 180_000, "quantity": 4,
                          "category": "food", "tags": []}
