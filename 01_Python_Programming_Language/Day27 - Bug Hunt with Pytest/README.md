# Day 27: Bug Hunt with Pytest 🐛

> **Phase 3: Advanced** · Level: Advanced · Time: about 2 hours

## What you will build

This day is reversed: the code is **already written** (`shopping_cart.py`) and it looks fine, but it hides **4 bugs**. Your job is to write the tests that expose them, then fix the code. This is how professionals work: tests first prove a bug exists, then they prove the fix works and that it never comes back.

## The specification (the truth)

`ShoppingCart` must behave like this. Anything in the code that disagrees is a bug.

| Method | Rule |
|--------|------|
| `add_item(name, price, qty=1)` | `price` ≥ 0 and `qty` ≥ 1, else `ValueError`. Adding an existing item **increases** its quantity. |
| `remove_item(name, qty=None)` | Unknown item raises `KeyError`. `qty=None` removes the item completely. Removing more than in the cart raises `ValueError`. When the quantity reaches 0 the item **disappears** from the cart. |
| `item_count()` | Total number of units (sum of quantities). |
| `subtotal()` | Sum of `price × qty`. |
| `apply_coupon(code)` | Case **insensitive**, spaces ignored. `SAVE10`: 10% off. `STUDENT20`: 20% off, max 100,000 discount. `FREESHIP`: free shipping. Anything else raises `ValueError`. Only one coupon at a time (a new one replaces the old one). |
| `discount()` | The discount from the current coupon (0 if none). |
| `shipping()` | 0 for an empty cart, 0 with `FREESHIP`, 0 when subtotal is **500,000 or more**, otherwise 30,000. |
| `total()` | `subtotal - discount + shipping`. |
| `checkout(gateway)` | Empty cart raises `ValueError`. Calls `gateway.charge(total)` once, which returns a transaction id. Returns `{"total": ..., "transaction_id": ...}` and empties the cart. If the gateway raises `PaymentError`, the cart is **not** emptied and the error propagates. |

## Concepts you will learn

| Concept | Quick example |
|---------|---------------|
| Arrange, Act, Assert | Set up, do one thing, check the result |
| Fixtures | `@pytest.fixture def cart(): return ShoppingCart()` |
| `@pytest.mark.parametrize` | One test, many inputs |
| `pytest.raises` | `with pytest.raises(ValueError, match="price"):` |
| Testing boundaries | 499,999 / 500,000 / 500,001 are where bugs live |
| Test doubles with `unittest.mock.Mock` | Fake a payment gateway; check `.assert_called_once_with(...)` |
| `side_effect` | Make a mock raise an exception |
| Coverage | `pip install pytest-cov` then `pytest --cov=shopping_cart --cov-report=term-missing` |
| Regression tests | Every bug you fix keeps its test forever |

## Your tasks

1. Read the spec above and `shopping_cart.py`. **Do not fix anything yet.**
2. In `test_shopping_cart.py`, a few example tests are written and passing. Replace every `pytest.fail("TODO ...")` with a real test as described in its docstring.
3. Run `python -m pytest -v`. Tests that fail on correct looking tests have found bugs. 🎯 Your goal: **4 failing tests, each caused by a different bug**.
4. Fix the 4 bugs in `shopping_cart.py` (each fix is 1 or 2 lines) until everything is green.
5. Bonus: reach 100% line coverage with `pytest-cov`.

## How to check your work

```bash
cd "Day27 - Bug Hunt with Pytest"
python -m pytest -v
pip install pytest-cov
python -m pytest --cov=shopping_cart --cov-report=term-missing
```

<details>
<summary>💡 Hints: where are the bugs? (open only after trying!)</summary>

* One bug is about adding the same item twice.
* One bug is about removing exactly all units of an item.
* One bug is about how people type coupon codes.
* One bug sits on a boundary value of shipping.

</details>

## Stretch goals ⭐

1. Use `hypothesis` (property based testing): "for any list of added items, `subtotal()` is never negative".
2. Write a `conftest.py` and move shared fixtures into it.
3. Set up GitHub Actions to run your tests on every push.

## Self-check questions

* Why should a test fail **before** you fix a bug?
* What is the difference between a mock and a real object? When is a mock a bad idea?
* 100% coverage does not mean bug free. Why not?
