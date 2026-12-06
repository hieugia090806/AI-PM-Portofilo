"""Tests for Day 15. Run: python -m pytest -v"""
import pytest

from bank import BankAccount, InsufficientFundsError


@pytest.fixture(autouse=True)
def reset_ids():
    BankAccount._next_id = 1   # every test starts counting ids from 1


def test_create_account():
    a = BankAccount("  Hieu ", 500)
    assert a.owner == "Hieu"
    assert a.balance == 500.0
    assert isinstance(a.balance, float)
    assert a.transactions == []


def test_default_balance():
    assert BankAccount("An").balance == 0.0


@pytest.mark.parametrize("owner, balance", [("", 0), ("   ", 10), ("An", -1)])
def test_invalid_account(owner, balance):
    with pytest.raises(ValueError):
        BankAccount(owner, balance)


def test_unique_ids():
    a, b, c = BankAccount("A"), BankAccount("B"), BankAccount("C")
    assert (a.id, b.id, c.id) == (1, 2, 3)


def test_balance_is_read_only():
    a = BankAccount("A", 10)
    with pytest.raises(AttributeError):
        a.balance = 999


def test_class_attributes_are_shared():
    assert BankAccount("A").bank_name == BankAccount("B").bank_name == "Swin Bank"


@pytest.mark.parametrize("amount, ok", [(1, True), (0.5, True), (0, False), (-5, False), ("10", False)])
def test_is_valid_amount(amount, ok):
    assert BankAccount.is_valid_amount(amount) is ok


def test_deposit_and_withdraw():
    a = BankAccount("A", 100)
    a.deposit(50)
    a.withdraw(30)
    assert a.balance == 120
    assert a.transactions == [("deposit", 50), ("withdraw", 30)]


def test_withdraw_too_much_changes_nothing():
    a = BankAccount("A", 100)
    with pytest.raises(InsufficientFundsError):
        a.withdraw(101)
    assert a.balance == 100
    assert a.transactions == []


@pytest.mark.parametrize("method", ["deposit", "withdraw"])
def test_invalid_amounts(method):
    a = BankAccount("A", 100)
    with pytest.raises(ValueError):
        getattr(a, method)(-5)


def test_transfer():
    a, b = BankAccount("A", 500), BankAccount("B")
    a.transfer_to(b, 200)
    assert (a.balance, b.balance) == (300, 200)
    assert a.transactions == [("transfer_out", 200)]
    assert b.transactions == [("transfer_in", 200)]


def test_failed_transfer_changes_nothing():
    a, b = BankAccount("A", 50), BankAccount("B", 10)
    with pytest.raises(InsufficientFundsError):
        a.transfer_to(b, 100)
    assert (a.balance, b.balance) == (50, 10)
    assert a.transactions == b.transactions == []


def test_from_string():
    a = BankAccount.from_string("Hieu,500")
    assert isinstance(a, BankAccount)
    assert (a.owner, a.balance) == ("Hieu", 500.0)


def test_str_and_repr():
    a = BankAccount("Hieu", 300)
    assert str(a) == "Account #1 (Hieu): 300.00 AUD"
    assert repr(a) == "BankAccount(owner='Hieu', balance=300.0)"


def test_statement():
    a, b = BankAccount("A", 0), BankAccount("B")
    a.deposit(100)
    a.withdraw(25.5)
    a.transfer_to(b, 10)
    assert a.statement().split("\n") == [
        "deposit         +100.00",
        "withdraw         -25.50",
        "transfer_out     -10.00",
        "balance           64.50",
    ]
