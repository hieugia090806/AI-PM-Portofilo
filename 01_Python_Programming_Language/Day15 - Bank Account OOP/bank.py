"""Day 15: Bank Account (OOP basics). Fill in every TODO, then run: python -m pytest -v"""


class InsufficientFundsError(Exception):
    """Raised when an account does not have enough money."""


class BankAccount:
    bank_name = "Swin Bank"   # class attribute: shared by every account
    currency = "AUD"
    _next_id = 1              # class level counter for unique ids

    def __init__(self, owner, balance=0):
        # TODO: validate owner and balance, set self.id, self.owner, self._balance, self.transactions
        raise NotImplementedError("TODO: implement this")

    @property
    def balance(self):
        """The current balance (read only)."""
        # TODO
        raise NotImplementedError("TODO: implement this")

    @staticmethod
    def is_valid_amount(amount):
        """Return True if amount is a number greater than 0."""
        # TODO
        raise NotImplementedError("TODO: implement this")

    @classmethod
    def from_string(cls, text):
        """Create an account from 'owner,balance'."""
        # TODO: split on ",", then return cls(owner, float(balance))
        raise NotImplementedError("TODO: implement this")

    def deposit(self, amount):
        """Add money. Invalid amount -> ValueError."""
        # TODO
        raise NotImplementedError("TODO: implement this")

    def withdraw(self, amount):
        """Take money out. Invalid amount -> ValueError; not enough -> InsufficientFundsError."""
        # TODO
        raise NotImplementedError("TODO: implement this")

    def transfer_to(self, other, amount):
        """Move money to another account. On failure neither account changes."""
        # TODO
        raise NotImplementedError("TODO: implement this")

    def statement(self):
        """Return a multi-line statement of every transaction plus the balance."""
        # TODO
        raise NotImplementedError("TODO: implement this")

    # Helper methods (private by convention). You may add more.
    pass

    def __str__(self):
        # TODO: "Account #1 (Hieu): 300.00 AUD"
        raise NotImplementedError("TODO: implement this")

    def __repr__(self):
        # TODO: "BankAccount(owner='Hieu', balance=300.0)"
        raise NotImplementedError("TODO: implement this")


if __name__ == "__main__":
    a = BankAccount("Hieu", 500)
    b = BankAccount.from_string("An,0")
    a.deposit(100)
    a.withdraw(50)
    a.transfer_to(b, 200)
    print(a, b, sep="\n")
    print(a.statement())
