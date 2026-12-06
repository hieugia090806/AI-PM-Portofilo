"""Tests for Day 19. Run: python -m pytest -v

Expected values are computed in Python from the raw shop data, so they do not depend on your SQL.
"""
import math
from collections import defaultdict
from pathlib import Path

import pytest

from sqlcheck import fresh_db, run_script

DAY = Path(__file__).parent
ORDER = ["insert_tiers", "enrol_buyers", "review_bonus", "assign_tiers", "remove_lapsed",
         "upsert_points", "book_price_increase"]
TIERS = [(1, "Bronze", 0, 0), (2, "Silver", 1000, 5), (3, "Gold", 5000, 10), (4, "Diamond", 20000, 15)]


def db_after(name):
    conn = fresh_db(DAY)
    for block in ORDER[: ORDER.index(name) + 1]:
        run_script(conn, DAY, block)
    return conn


@pytest.fixture(scope="module")
def raw():
    conn = fresh_db(DAY)
    orders = {r[0]: r for r in conn.execute("SELECT order_id, customer_id, order_date, status FROM orders")}
    spent = defaultdict(int)
    for order_id, amount in conn.execute("SELECT order_id, amount FROM payments"):
        spent[orders[order_id][1]] += amount
    reviewers = {r[0] for r in conn.execute("SELECT customer_id FROM reviews")}
    active_2026 = {o[1] for o in orders.values() if o[2] >= "2026-01-01" and o[3] != "cancelled"}
    books = dict(conn.execute("SELECT product_id, price FROM products WHERE category_id = 10"))
    return {"spent": spent, "reviewers": reviewers, "active": active_2026, "books": books}


def expected_points(raw):
    return {c: s // 10000 + (500 if c in raw["reviewers"] else 0) for c, s in raw["spent"].items()}


def tier_for(points):
    return max(t[0] for t in TIERS if t[2] <= points)


def members(conn):
    return {r[0]: (r[1], r[2]) for r in conn.execute("SELECT customer_id, tier_id, points FROM loyalty_members")}


def test_insert_tiers():
    rows = db_after("insert_tiers").execute(
        "SELECT tier_id, name, min_points, discount_pct FROM loyalty_tiers ORDER BY tier_id").fetchall()
    assert rows == TIERS


def test_enrol_buyers(raw):
    m = members(db_after("enrol_buyers"))
    assert set(m) == set(raw["spent"]), "every customer with a payment must be enrolled exactly once"
    assert all(tier == 1 for tier, _ in m.values())
    assert {c: p for c, (_, p) in m.items()} == {c: s // 10000 for c, s in raw["spent"].items()}


def test_review_bonus(raw):
    m = members(db_after("review_bonus"))
    assert {c: p for c, (_, p) in m.items()} == expected_points(raw)


def test_assign_tiers(raw):
    m = members(db_after("assign_tiers"))
    assert {c: t for c, (t, _) in m.items()} == {c: tier_for(p) for c, p in expected_points(raw).items()}
    assert len({t for t, _ in m.values()}) >= 3, "members should be spread over several tiers"


def test_remove_lapsed(raw):
    m = members(db_after("remove_lapsed"))
    assert set(m) == set(raw["spent"]) & raw["active"]


def test_upsert_points(raw):
    before = members(db_after("remove_lapsed"))
    after = members(db_after("upsert_points"))
    assert 7 not in before and after[7] == (1, 300)
    assert 26 in before and after[26][1] == before[26][1] + 300
    assert len(after) == len(before) + 1


def test_book_price_increase(raw):
    conn = db_after("book_price_increase")
    prices = dict(conn.execute("SELECT product_id, price FROM products WHERE category_id = 10"))
    # SQLite rounds halves away from zero (724.5 -> 725); Python's round() would give 724
    assert prices == {pid: math.floor(p * 1.05 / 1000 + 0.5) * 1000 for pid, p in raw["books"].items()}
    assert conn.execute("SELECT typeof(price) FROM products WHERE category_id = 10").fetchone()[0] == "integer"
    other = conn.execute("SELECT price FROM products WHERE product_id = 1").fetchone()[0]
    assert other == fresh_db(DAY).execute("SELECT price FROM products WHERE product_id = 1").fetchone()[0]
