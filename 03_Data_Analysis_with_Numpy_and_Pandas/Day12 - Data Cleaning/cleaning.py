"""Day 12: Data cleaning. data/customers_raw.csv is a messy export of the 60 VinaShop customers.

Fill in every TODO, then run: python -m pytest -v
"""
import pandas as pd

MISSING_MARKERS = ["", "N/A", "unknown"]


def load_raw(path):
    """Read the raw file with every column as text (dtype=str) and with MISSING_MARKERS treated as NaN
    (na_values=...). customer_id stays text for now."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def clean_names(s):
    """Strip spaces and use Title Case: ' hoa ' -> 'Hoa', 'HO CHI MINH CITY ' -> 'Ho Chi Minh City'."""
    # TODO: .str.strip().str.title()
    raise NotImplementedError("TODO: implement this")


def clean_email(s):
    """Strip and lower case. Anything without '@' becomes NaN."""
    # TODO: .where(condition) keeps values where condition is True, NaN elsewhere
    raise NotImplementedError("TODO: implement this")


def clean_phone(s):
    """Keep digits only; '+84...' becomes '0...'; anything that is not then 10 digits becomes NaN.
    Examples: '0912 345 678' -> '0912345678', '+84912345678' -> '0912345678'."""
    # TODO: .str.replace(r"\\D", "", regex=True), then fix the 84 prefix, then .where(len == 10)
    raise NotImplementedError("TODO: implement this")


def parse_mixed_dates(s):
    """Dates come as 'YYYY-MM-DD' or 'DD/MM/YYYY'. Parse both: try the first format with errors='coerce',
    then fill the failures with the second format."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def clean_birth_year(s):
    """'1995' and '1995.0' -> 1995; missing stays missing. Return the nullable integer dtype 'Int64'."""
    # TODO: pd.to_numeric(..., errors="coerce").astype("Int64")
    raise NotImplementedError("TODO: implement this")


def clean_customers(path):
    """Full pipeline: load_raw, clean every column, customer_id as int, drop duplicate customer_id rows
    (keep the first), sort by customer_id and reset the index. Keep the original column order."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def quality_report(raw, clean):
    """{'raw_rows', 'clean_rows', 'duplicates_removed', 'missing_email', 'missing_phone', 'missing_birth_year'}
    with the missing counts measured on the clean data."""
    # TODO
    raise NotImplementedError("TODO: implement this")


if __name__ == "__main__":
    import sys
    from pathlib import Path as _Path
    sys.path.insert(0, str(_Path(__file__).resolve().parents[1]))   # find vinashop.py in the top folder
    from vinashop import path
    print(clean_customers(path("customers_raw.csv")).head(10))
