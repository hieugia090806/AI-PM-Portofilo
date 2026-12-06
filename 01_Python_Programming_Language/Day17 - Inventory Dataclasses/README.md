# Day 17: Inventory Manager with Dataclasses 🏷️

> **Phase 2: Intermediate** · Level: Intermediate+ · Time: about 1.5 hours

## What you will build

A shop inventory: products with categories, stock movements (restock / sale) that can never be edited after they happen, low stock alerts and a stock value report. Today you will write **far less boilerplate** than on Day 15 thanks to `@dataclass` and `Enum`.

```python
>>> inv = Inventory()
>>> inv.add(Product("kb-01", "Keyboard", 450_000, quantity=10, category=Category.ELECTRONICS))
>>> inv.sell("KB-01", 8)
>>> inv.low_stock()
[Product(sku='KB-01', name='Keyboard', price=450000, quantity=2, category=<Category.ELECTRONICS: 'electronics'>, tags=[])]
>>> inv.history[-1]
StockMovement(sku='KB-01', change=-8, reason='sale')
```

## Concepts you will learn

| Concept | Quick example |
|---------|---------------|
| `@dataclass` | Auto-generates `__init__`, `__repr__`, `__eq__` from type annotated fields |
| Defaults and `field(default_factory=list)` | Never use a bare `[]` default (remember Day 08!) |
| `__post_init__` | Validate or normalise fields after `__init__` |
| `@dataclass(frozen=True)` | Immutable objects; assigning raises `FrozenInstanceError` |
| `@dataclass(order=True)` | Auto `<`, `>` comparison by fields in order |
| `dataclasses.asdict` | Convert to a plain dict (great for JSON) |
| `enum.Enum` | A fixed set of named values: `Category.FOOD`, `Category("food")` |
| `@property` on a dataclass | Computed values like `total_value` |

## Your tasks (in `inventory.py`)

1. `Category` (given): an `Enum` with `ELECTRONICS`, `FOOD`, `CLOTHING`, `OTHER`.
2. `Product` dataclass with fields `sku: str`, `name: str`, `price: int`, `quantity: int = 0`, `category: Category = Category.OTHER`, `tags: list[str]` (empty list by default).
   * `__post_init__`: upper case and strip the `sku`; negative `price` or `quantity` raises `ValueError`; if `category` is given as a string like `"food"`, convert it to the `Category` member.
   * `total_value` property: `price * quantity`.
3. `StockMovement`: a **frozen** dataclass with `sku: str`, `change: int`, `reason: str`.
4. `Inventory` (a normal class, given `__init__`):
   * `add(product)`: duplicate SKU raises `ValueError`; records `StockMovement(sku, quantity, "initial")` when quantity > 0.
   * `get(sku)`: case insensitive lookup; unknown raises `KeyError`.
   * `restock(sku, amount)` / `sell(sku, amount)`: amount must be > 0 (`ValueError`); selling more than in stock raises `OutOfStockError`. Each records a movement (`"restock"` with `+amount` / `"sale"` with `-amount`).
   * `low_stock(threshold=5)`: products with `quantity < threshold`, lowest quantity first.
   * `total_value()`: sum over all products.
   * `value_by_category()`: `{Category: total value}` for categories that have products.
   * `to_records()`: a list of dicts via `asdict`, with the category stored as its **value** (`"food"`), ready for JSON.

## How to check your work

```bash
cd "Day17 - Inventory Dataclasses"
python -m pytest -v
python inventory.py
```

<details>
<summary>💡 Hints</summary>

* `tags: list[str] = field(default_factory=list)`
* In `__post_init__`: `if isinstance(self.category, str): self.category = Category(self.category)`.
* `asdict(p)` returns a new dict; replace its `"category"` key with `p.category.value`.

</details>

## Stretch goals ⭐

1. Use `@dataclass(slots=True)` and compare memory with `sys.getsizeof`.
2. Save and load the inventory as JSON with `to_records()` and a `from_records()` class method.
3. Add a `Supplier` dataclass and a reorder report.

## Self-check questions

* What does `@dataclass` write for you? What does it **not** write?
* Why is `StockMovement` frozen? What real world rule does that model?
* Why do Enums beat plain strings like `"food"` for categories?
