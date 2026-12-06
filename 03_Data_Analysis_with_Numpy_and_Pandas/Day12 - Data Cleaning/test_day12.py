"""Tests for Day 12. Run: python -m pytest -v

The cleaned data is compared with the original, clean customers.csv: real ground truth!
"""
import pandas as pd
import pytest

import cleaning as m
from checker import Expected
from vinashop import load, path

E = Expected(__file__)
RAW = path("customers_raw.csv")


@pytest.fixture(scope="module")
def truth():
    c = load("customers").merge(load("cities")[["city_id", "name"]].rename(columns={"name": "city"}), on="city_id")
    return c.sort_values("customer_id").reset_index(drop=True)


def test_load_raw():
    raw = m.load_raw(RAW)
    assert len(raw) == 64
    assert (raw.dtypes == object).all() or all(pd.api.types.is_string_dtype(t) for t in raw.dtypes)
    assert not raw["email"].isin(["N/A", ""]).any()


def test_clean_names():
    out = m.clean_names(pd.Series([" hoa ", "HO CHI MINH CITY ", "da nang"]))
    assert out.tolist() == ["Hoa", "Ho Chi Minh City", "Da Nang"]


def test_clean_email():
    out = m.clean_email(pd.Series([" An.Le@Gmail.com", "no-at-sign", None]))
    assert out.iloc[0] == "an.le@gmail.com" and out.iloc[1:].isna().all()


def test_clean_phone():
    out = m.clean_phone(pd.Series(["0912 345 678", "0912.345.678", "+84912345678", "12345", None]))
    assert out.iloc[:3].tolist() == ["0912345678"] * 3 and out.iloc[3:].isna().all()


def test_parse_mixed_dates():
    out = m.parse_mixed_dates(pd.Series(["2025-07-09", "03/01/2024", "nonsense"]))
    assert out.iloc[0] == pd.Timestamp("2025-07-09") and out.iloc[1] == pd.Timestamp("2024-01-03")
    assert pd.isna(out.iloc[2])


def test_clean_birth_year():
    out = m.clean_birth_year(pd.Series(["1995", "1977.0", None]))
    assert str(out.dtype) == "Int64" and out.iloc[:2].tolist() == [1995, 1977] and pd.isna(out.iloc[2])


def test_clean_customers_matches_ground_truth(truth):
    clean = m.clean_customers(RAW)
    assert len(clean) == 60 and clean["customer_id"].is_unique
    assert list(clean.columns) == ["customer_id", "first_name", "last_name", "email", "phone", "city",
                                   "signup_date", "birth_year"]
    for col in ["first_name", "last_name", "city"]:
        assert (clean[col] == truth[col]).all(), f"{col} does not match the original data"
    assert (clean["signup_date"] == truth["signup_date"]).all()
    assert (clean["phone"].fillna("") == truth["phone"].fillna("")).all()
    assert (clean["email"].fillna("") == truth["email"].fillna("")).all()
    assert (clean["birth_year"].fillna(0).astype(int) == truth["birth_year"].fillna(0).astype(int)).all()


def test_quality_report():
    raw = m.load_raw(RAW)
    E.check("quality_report", m.quality_report(raw, m.clean_customers(RAW)))
