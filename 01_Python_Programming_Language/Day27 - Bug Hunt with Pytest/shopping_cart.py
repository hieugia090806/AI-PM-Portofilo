"""Day 27: Shopping cart under test. It contains 4 bugs. Find them with tests, then fix them."""


class PaymentError(Exception):
    """Raised by a payment gateway when a charge fails."""


COUPONS = {"SAVE10", "STUDENT20", "FREESHIP"}
SHIPPING_FEE = 30_000
FREE_SHIPPING_FROM = 500_000


class ShoppingCart:
    def __init__(self):
        self.items = {}       # name -> {"price": float, "qty": int}
        self.coupon = None

    def add_item(self, name, price, qty=1):
        if price < 0:
            raise ValueError("price cannot be negative")
        if qty < 1:
            raise ValueError("qty must be at least 1")
        if name in self.items:
            self.items[name]["qty"] = qty
        else:
            self.items[name] = {"price": price, "qty": qty}

    def remove_item(self, name, qty=None):
        if name not in self.items:
            raise KeyError(name)
        current = self.items[name]["qty"]
        if qty is None:
            del self.items[name]
        elif qty > current:
            raise ValueError(f"only {current} x {name} in cart")
        elif qty < current or qty == current:
            self.items[name]["qty"] = current - qty

    def item_count(self):
        return sum(item["qty"] for item in self.items.values())

    def subtotal(self):
        return sum(item["price"] * item["qty"] for item in self.items.values())

    def apply_coupon(self, code):
        code = code.strip()
        if code not in COUPONS:
            raise ValueError(f"Unknown coupon: {code}")
        self.coupon = code

    def discount(self):
        if self.coupon == "SAVE10":
            return self.subtotal() * 0.10
        if self.coupon == "STUDENT20":
            return min(self.subtotal() * 0.20, 100_000)
        return 0

    def shipping(self):
        if not self.items or self.coupon == "FREESHIP":
            return 0
        if self.subtotal() > FREE_SHIPPING_FROM:
            return 0
        return SHIPPING_FEE

    def total(self):
        return self.subtotal() - self.discount() + self.shipping()

    def checkout(self, gateway):
        if not self.items:
            raise ValueError("cart is empty")
        total = self.total()
        transaction_id = gateway.charge(total)
        self.items.clear()
        self.coupon = None
        return {"total": total, "transaction_id": transaction_id}
