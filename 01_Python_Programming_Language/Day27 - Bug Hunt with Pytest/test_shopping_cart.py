"""Tests for Day 27. YOUR job: replace every pytest.fail("TODO ...") with a real test.

Run: python -m pytest -v
"""
from unittest.mock import Mock

import pytest

from shopping_cart import PaymentError, ShoppingCart


# ---------------------------------------------------------------- fixtures
@pytest.fixture
def cart():
    return ShoppingCart()


@pytest.fixture
def full_cart():
    c = ShoppingCart()
    c.add_item("keyboard", 450_000)
    c.add_item("mouse", 150_000, qty=2)
    return c


# ---------------------------------------------------------------- examples (already passing)
def test_new_cart_is_empty(cart):
    assert cart.items == {}
    assert cart.subtotal() == 0
    assert cart.item_count() == 0


def test_subtotal(full_cart):
    assert full_cart.subtotal() == 750_000


@pytest.mark.parametrize("price, qty", [(-1, 1), (100, 0), (100, -3)])
def test_add_item_rejects_bad_input(cart, price, qty):
    with pytest.raises(ValueError):
        cart.add_item("x", price, qty)


def test_checkout_charges_gateway(full_cart):
    gateway = Mock()
    gateway.charge.return_value = "TX-001"
    receipt = full_cart.checkout(gateway)
    gateway.charge.assert_called_once_with(750_000)
    assert receipt == {"total": 750_000, "transaction_id": "TX-001"}
    assert full_cart.items == {}


# ---------------------------------------------------------------- your tests
def test_add_same_item_twice_increases_quantity(cart):
    """Add 'pen' with qty=2, then again with qty=3. item_count() should be 5."""
    pytest.fail("TODO: write this test")


def test_remove_item_completely(full_cart):
    """remove_item('mouse') without qty removes it from full_cart.items."""
    pytest.fail("TODO: write this test")


def test_remove_some_units(full_cart):
    """remove_item('mouse', 1) leaves 1 mouse in the cart."""
    pytest.fail("TODO: write this test")


def test_remove_all_units_deletes_item(full_cart):
    """remove_item('mouse', 2) must make 'mouse' disappear from full_cart.items."""
    pytest.fail("TODO: write this test")


def test_remove_errors(full_cart):
    """Unknown item -> KeyError; removing 3 mice when there are 2 -> ValueError."""
    pytest.fail("TODO: write this test")


def test_coupons(full_cart):
    """Use parametrize over (code, expected discount) for SAVE10 and STUDENT20 on full_cart.
    Remember the STUDENT20 cap. Tip: you may rename this test and add the decorator."""
    pytest.fail("TODO: write this test")


def test_coupon_is_case_insensitive(full_cart):
    """apply_coupon('  save10 ') must work like 'SAVE10'."""
    pytest.fail("TODO: write this test")


def test_unknown_coupon(full_cart):
    """apply_coupon('FREE100') raises ValueError."""
    pytest.fail("TODO: write this test")


def test_shipping_boundaries(cart):
    """Parametrize subtotals 0 (empty cart), 499_999, 500_000, 500_001 -> 0, 30_000, 0, 0."""
    pytest.fail("TODO: write this test")


def test_freeship_coupon(cart):
    """A small cart with FREESHIP pays no shipping."""
    pytest.fail("TODO: write this test")


def test_total(full_cart):
    """SAVE10 on full_cart: total = 750_000 - 75_000 + 0."""
    pytest.fail("TODO: write this test")


def test_checkout_empty_cart(cart):
    """checkout on an empty cart raises ValueError and never calls the gateway."""
    pytest.fail("TODO: write this test")


def test_failed_payment_keeps_cart(full_cart):
    """gateway.charge.side_effect = PaymentError('declined'): checkout re-raises and items stay."""
    pytest.fail("TODO: write this test")
