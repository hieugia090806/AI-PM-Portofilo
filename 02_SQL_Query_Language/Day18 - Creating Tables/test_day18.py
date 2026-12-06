"""Tests for Day 18. Run: python -m pytest -v"""
import sqlite3
from pathlib import Path

import pytest

from sqlcheck import fresh_db, run_script

DAY = Path(__file__).parent
ORDER = ["create_loyalty_tiers", "create_loyalty_members", "create_member_badges",
         "add_referral_code", "create_vip_snapshot", "drop_badges_safely"]


def setup_until(name):
    conn = fresh_db(DAY)
    for block in ORDER[: ORDER.index(name) + 1]:
        run_script(conn, DAY, block)
    return conn


def columns(conn, table):
    return {row[1]: {"type": row[2].upper(), "notnull": bool(row[3]), "default": row[4], "pk": row[5]}
            for row in conn.execute(f"PRAGMA table_info({table})")}


def test_loyalty_tiers_structure():
    cols = columns(setup_until("create_loyalty_tiers"), "loyalty_tiers")
    assert list(cols) == ["tier_id", "name", "min_points", "discount_pct"]
    assert cols["tier_id"]["pk"] == 1
    assert cols["name"]["notnull"] and cols["min_points"]["notnull"]


def test_loyalty_tiers_constraints():
    conn = setup_until("create_loyalty_tiers")
    conn.execute("INSERT INTO loyalty_tiers (tier_id, name, min_points) VALUES (1, 'Bronze', 0)")
    assert conn.execute("SELECT discount_pct FROM loyalty_tiers").fetchone()[0] == 0, "discount_pct default must be 0"
    bad = [
        "INSERT INTO loyalty_tiers (name, min_points) VALUES ('Bronze', 10)",            # duplicate name
        "INSERT INTO loyalty_tiers (name, min_points) VALUES (NULL, 10)",                # missing name
        "INSERT INTO loyalty_tiers (name, min_points) VALUES ('Neg', -1)",               # negative points
        "INSERT INTO loyalty_tiers (name, min_points, discount_pct) VALUES ('X', 1, 40)",  # discount too big
    ]
    for sql in bad:
        with pytest.raises(sqlite3.IntegrityError):
            conn.execute(sql)


def test_loyalty_members_structure_and_defaults():
    conn = setup_until("create_loyalty_members")
    cols = columns(conn, "loyalty_members")
    assert list(cols) == ["member_id", "customer_id", "tier_id", "points", "joined_on"]
    conn.execute("INSERT INTO loyalty_tiers (tier_id, name, min_points) VALUES (1, 'Bronze', 0)")
    conn.execute("INSERT INTO loyalty_members (customer_id, tier_id) VALUES (1, 1)")
    assert conn.execute("SELECT points, joined_on FROM loyalty_members").fetchone() == (0, "2026-06-30")


def test_loyalty_members_constraints():
    conn = setup_until("create_loyalty_members")
    conn.execute("INSERT INTO loyalty_tiers (tier_id, name, min_points) VALUES (1, 'Bronze', 0)")
    conn.execute("INSERT INTO loyalty_members (customer_id, tier_id) VALUES (1, 1)")
    bad = [
        "INSERT INTO loyalty_members (customer_id, tier_id) VALUES (1, 1)",        # customer already a member
        "INSERT INTO loyalty_members (customer_id, tier_id) VALUES (9999, 1)",     # unknown customer (FK)
        "INSERT INTO loyalty_members (customer_id, tier_id) VALUES (2, 99)",       # unknown tier (FK)
        "INSERT INTO loyalty_members (customer_id, tier_id, points) VALUES (3, 1, -5)",
        "INSERT INTO loyalty_members (customer_id) VALUES (4)",                    # tier required
    ]
    for sql in bad:
        with pytest.raises(sqlite3.IntegrityError):
            conn.execute(sql)


def test_member_badges_composite_key():
    conn = setup_until("create_member_badges")
    pk = {name: info["pk"] for name, info in columns(conn, "member_badges").items()}
    assert pk["member_id"] > 0 and pk["badge"] > 0, "primary key must be (member_id, badge)"
    conn.execute("INSERT INTO loyalty_tiers (tier_id, name, min_points) VALUES (1, 'Bronze', 0)")
    conn.execute("INSERT INTO loyalty_members (member_id, customer_id, tier_id) VALUES (1, 1, 1), (2, 2, 1)")
    conn.execute("INSERT INTO member_badges (member_id, badge) VALUES (1, 'first_order'), (2, 'first_order')")
    with pytest.raises(sqlite3.IntegrityError):
        conn.execute("INSERT INTO member_badges (member_id, badge) VALUES (1, 'first_order')")
    with pytest.raises(sqlite3.IntegrityError):
        conn.execute("INSERT INTO member_badges (member_id, badge) VALUES (42, 'ghost')")


def test_add_referral_code():
    cols = columns(setup_until("add_referral_code"), "loyalty_members")
    assert "referral_code" in cols and not cols["referral_code"]["notnull"]


def test_vip_snapshot():
    conn = setup_until("create_vip_snapshot")
    assert [c for c in columns(conn, "vip_customers")] == ["customer_id", "total_spent"]
    expected = conn.execute("""
        SELECT COUNT(*) FROM (SELECT o.customer_id FROM payments p JOIN orders o ON o.order_id = p.order_id
                              GROUP BY o.customer_id HAVING SUM(p.amount) >= 50000000)""").fetchone()[0]
    got = conn.execute("SELECT COUNT(*), MIN(total_spent) FROM vip_customers").fetchone()
    assert got[0] == expected and got[0] > 0
    assert got[1] >= 50_000_000


def test_drop_badges_safely_twice():
    conn = setup_until("drop_badges_safely")
    run_script(conn, DAY, "drop_badges_safely")       # second time must not fail
    tables = {r[0] for r in conn.execute("SELECT name FROM sqlite_master WHERE type = 'table'")}
    assert "member_badges" not in tables and "loyalty_members" in tables
