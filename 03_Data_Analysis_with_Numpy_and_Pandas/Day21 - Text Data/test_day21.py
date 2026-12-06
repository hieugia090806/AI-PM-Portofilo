"""Tests for Day 21. Run: python -m pytest -v"""
import pandas as pd

import text_data as m
from checker import Expected
from vinashop import load

E = Expected(__file__)


def test_email_domains():
    out = m.email_domains(load("customers"))
    assert out.sum() == load("customers")["email"].notna().sum()
    E.check("email_domains", out)


def test_extract_unit_codes():
    text = pd.Series(["Enrolled in COS30082 and INF10025", "no codes here", "COS40005, cos40007, XCOS300821"])
    assert m.extract_unit_codes(text) == ["COS30082", "INF10025", "COS40005"]


def test_keyword_flags():
    r = load("reviews")
    flags = m.keyword_flags(r, ["delivery", "quality", "expensive"])
    assert list(flags.columns) == ["delivery", "quality", "expensive"] and flags.index.equals(r.index)
    E.check("keyword_counts", flags.sum())


def test_top_words():
    E.check("top_words", m.top_words(load("reviews"), 6))


def test_parse_properties():
    out = m.parse_properties(load("events"))
    assert list(out.columns) == ["event_id", "event_type", "product_id", "device", "source", "value"]
    assert out.loc[out.event_type != "purchase", "value"].isna().all()
    E.check("parse_properties_head", out.head(8))


def test_mask_emails():
    c = pd.DataFrame({"email": ["lan.nguyen@gmail.com", None, "an@swin.edu.au"]})
    out = m.mask_emails(c)
    assert out.iloc[0] == "l***@gmail.com" and pd.isna(out.iloc[1]) and out.iloc[2] == "a***@swin.edu.au"


def test_name_initials():
    c = pd.DataFrame({"first_name": ["lan", "Minh"], "last_name": ["Nguyen", "tran"]})
    assert m.name_initials(c).tolist() == ["L.N.", "M.T."]
