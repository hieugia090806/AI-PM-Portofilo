# Day 15: Bank Account (OOP basics) 🏦

> **Phase 2: Intermediate** · Level: Intermediate · Time: about 2 hours

## What you will build

Your first real **class**: a bank account that protects its balance, records every transaction, can transfer money to another account and prints a statement.

```python
>>> a = BankAccount("Hieu", 500)
>>> b = BankAccount("An")
>>> a.transfer_to(b, 200)
>>> a.balance, b.balance
(300.0, 200.0)
>>> a.balance = 1_000_000
AttributeError: property 'balance' of 'BankAccount' object has no setter
>>> print(a)
Account #1 (Hieu): 300.00 AUD
```

## Concepts you will learn

| Concept | Quick example |
|---------|---------------|
| Class and instance | `class Dog:` is the blueprint; `rex = Dog()` is an object |
| `__init__` and `self` | Sets up each new object's data |
| Instance vs class attributes | `self.owner` is per object; `BankAccount.bank_name` is shared |
| Methods | Functions that belong to a class: `account.deposit(100)` |
| Encapsulation | A leading underscore `_balance` means "internal, do not touch" |
| `@property` | Read-only access: `account.balance` without brackets |
| `__str__` vs `__repr__` | Human friendly text vs developer text |
| `@classmethod` | An alternative constructor: `BankAccount.from_string("Hieu,500")` |
| `@staticmethod` | A helper that needs neither `self` nor `cls` |
| Custom exceptions in classes | `raise InsufficientFundsError(...)` |

## Your tasks (in `bank.py`)

1. `__init__(owner, balance=0)`: owner cannot be empty (strip it); balance cannot be negative (`ValueError`). Store the balance as `float` in `self._balance`. Give every account a unique id from the class counter `_next_id` (first account is `1`). Start `self.transactions` as an empty list.
2. `balance` property: read only.
3. `is_valid_amount(amount)` (static): `True` for numbers greater than 0.
4. `deposit(amount)`: invalid amount raises `ValueError`. Record `("deposit", amount)` in `transactions`.
5. `withdraw(amount)`: invalid amount raises `ValueError`; not enough money raises `InsufficientFundsError` (and nothing changes). Record `("withdraw", amount)`.
6. `transfer_to(other, amount)`: withdraw here, deposit there; record `("transfer_out", amount)` and `("transfer_in", amount)` instead of withdraw/deposit. If it fails, **neither** account changes.
7. `from_string(text)` (class method): `"Hieu,500"` creates `BankAccount("Hieu", 500.0)`.
8. `__str__`: `"Account #1 (Hieu): 300.00 AUD"`. `__repr__`: `"BankAccount(owner='Hieu', balance=300.0)"`.
9. `statement()`: a multi-line string, one line per transaction like `"deposit         +100.00"` / `"withdraw         -50.00"` (`f"{kind:<12}{sign + format(amount, '.2f'):>11}"` where sign is `+` or `-`), and a final line `f"{'balance':<12}{self._balance:>11.2f}"`.

## How to check your work

```bash
cd "Day15 - Bank Account OOP"
python -m pytest -v
python bank.py
```

<details>
<summary>💡 Hints</summary>

* Unique ids: inside `__init__`, `self.id = BankAccount._next_id` then `BankAccount._next_id += 1`. Why must you write `BankAccount._next_id` and not `self._next_id += 1`? (Try both!)
* For a safe transfer, check everything **before** changing anything.
* `@property` turns a method into something you read like an attribute.

</details>

## Stretch goals ⭐

1. Add `__eq__` (same id) and make accounts sortable by balance with `__lt__`.
2. A daily withdrawal limit stored as a class attribute.
3. Save and load accounts with JSON (`to_dict()` / `from_dict()`).

## Self-check questions

* What is `self`, and why is it the first parameter of every method?
* What is the difference between a class attribute and an instance attribute? What goes wrong if you use a list as a class attribute?
* Python does not have real `private`. What does the underscore in `_balance` actually do?
