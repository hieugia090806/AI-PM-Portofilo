"""Day 08: Expense Tracker (data structures).

Every expense is a dict: {"amount": float, "category": str, "note": str}
Fill in every TODO, then run: python -m pytest -v
"""


def create_expense(amount, category, note=""):
    """Return a new expense dict.

    - amount must be > 0, else raise ValueError
    - category is stripped and lower cased; empty category -> ValueError
    - amount is stored as float
    """
    # TODO
    raise NotImplementedError("TODO: implement this")


def add_expense(expenses, expense):
    """Append expense to the list IN PLACE. Return nothing."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def total_spent(expenses):
    """Return the total of all amounts, rounded to 2 decimals. Use sum()."""
    # TODO: sum(e["amount"] for e in expenses)
    raise NotImplementedError("TODO: implement this")


def total_by_category(expenses):
    """Return {category: total amount}."""
    totals = {}
    # TODO: loop over expenses and add up with totals.get(cat, 0)
    pass
    return totals


def filter_by_category(expenses, category):
    """Return expenses whose category matches (case insensitive). Use a list comprehension."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def unique_categories(expenses):
    """Return a set of all categories. Use a set comprehension."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def top_n_expenses(expenses, n=3):
    """Return the n largest expenses, biggest first. Use sorted() with a lambda key."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def category_percentages(expenses):
    """Return {category: percent of total}, each rounded to 1 decimal.

    Return {} if there are no expenses. Use a dict comprehension.
    """
    # TODO: reuse total_by_category and total_spent
    raise NotImplementedError("TODO: implement this")


def search_notes(expenses, keyword):
    """Return expenses whose note contains keyword (case insensitive)."""
    # TODO
    raise NotImplementedError("TODO: implement this")


# ---------------------------------------------------------------- CLI
def print_expenses(expenses):
    if not expenses:
        print("  (empty)")
        return
    # enumerate gives a counter; start=1 makes it begin at 1
    for i, e in enumerate(expenses, start=1):
        print(f"  {i:>2}. {e['category']:<12} {e['amount']:>12,.0f}  {e['note']}")


def main():
    expenses = []
    menu = "\n1) Add  2) List  3) Summary  4) Top 3  5) Search  0) Exit\n> "
    while True:
        choice = input(menu).strip()
        if choice == "0":
            print("Bye!")
            break
        elif choice == "1":
            # TODO: ask for amount, category, note
            #   use try / except ValueError to catch both float() errors and create_expense errors
            pass
        elif choice == "2":
            print_expenses(expenses)
        elif choice == "3":
            # TODO: print the total, then each category with its total and percentage
            pass
        elif choice == "4":
            print_expenses(top_n_expenses(expenses))
        elif choice == "5":
            # TODO: ask for a keyword and print search_notes results
            pass
        else:
            print("Invalid option.")


if __name__ == "__main__":
    main()
