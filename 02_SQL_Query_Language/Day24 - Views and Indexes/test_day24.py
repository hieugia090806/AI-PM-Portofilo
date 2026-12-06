"""Tests for Day 24. Run: python -m pytest -v"""
import sqlite3
from pathlib import Path

import pytest

from sqlcheck import fresh_db, load_queries, run_script, strip_comments

DAY = Path(__file__).parent


@pytest.fixture
def conn():
    c = fresh_db(DAY)
    for name, sql in load_queries(DAY / "queries.sql").items():
        if strip_comments(sql):          # skip blocks you have not written yet, so each test reports on its own
            run_script(c, DAY, name)
    return c


def objects(conn, kind):
    return {r[0]: r[1] for r in conn.execute("SELECT name, sql FROM sqlite_master WHERE type = ?", (kind,))}


def index_columns(conn, index):
    return [r[2] for r in conn.execute(f"PRAGMA index_info({index})")]


def plan(conn, sql):
    return " | ".join(r[3] for r in conn.execute("EXPLAIN QUERY PLAN " + sql))


def test_view_customer_spend(conn):
    assert "v_customer_spend" in objects(conn, "view")
    got = conn.execute("SELECT customer_id, payments, total_spent FROM v_customer_spend ORDER BY customer_id").fetchall()
    want = conn.execute("""SELECT o.customer_id, COUNT(*), SUM(p.amount) FROM payments p
                           JOIN orders o ON o.order_id = p.order_id GROUP BY o.customer_id ORDER BY 1""").fetchall()
    assert got == want


def test_view_monthly_kpis(conn):
    rows = conn.execute("SELECT month, orders, cancelled, cancel_rate_pct FROM v_monthly_kpis ORDER BY month").fetchall()
    assert len(rows) == 18
    assert sum(r[1] for r in rows) == 300 and sum(r[2] for r in rows) == 27
    for month, orders, cancelled, pct in rows:
        assert pct == round(100.0 * cancelled / orders, 1)


def test_view_is_not_a_copy(conn):
    """A view is a saved query: new data shows up immediately."""
    before = conn.execute("SELECT total_spent FROM v_customer_spend WHERE customer_id = 11").fetchone()[0]
    conn.execute("INSERT INTO payments (order_id, method, amount, paid_at) "
                 "SELECT order_id, 'card', 1000, '2026-06-30 12:00:00' FROM orders WHERE customer_id = 11 LIMIT 1")
    after = conn.execute("SELECT total_spent FROM v_customer_spend WHERE customer_id = 11").fetchone()[0]
    assert after == before + 1000


def test_indexes_exist_with_right_columns(conn):
    idx = objects(conn, "index")
    assert index_columns(conn, "idx_orders_customer_date") == ["customer_id", "order_date"]
    assert index_columns(conn, "idx_payments_order") == ["order_id"]
    assert index_columns(conn, "idx_orders_open") == ["order_date"]
    assert "WHERE" in idx["idx_orders_open"].upper(), "idx_orders_open must be a partial index"


def test_query_plan_uses_composite_index(conn):
    p = plan(conn, "SELECT order_id FROM orders WHERE customer_id = 11 AND order_date >= '2026-01-01'")
    assert "idx_orders_customer_date" in p, p


def test_query_plan_uses_payment_index(conn):
    p = plan(conn, "SELECT amount FROM payments WHERE order_id = 42")
    assert "idx_payments_order" in p, p


def test_partial_index_used_for_open_orders(conn):
    p = plan(conn, "SELECT order_id FROM orders WHERE status IN ('pending', 'shipped') AND order_date >= '2026-06-01'")
    assert "idx_orders_open" in p, p


def test_unique_index_blocks_duplicate_names(conn):
    with pytest.raises(sqlite3.IntegrityError):
        conn.execute("INSERT INTO products (name, category_id, price, cost, launched_date) "
                     "VALUES ('iPhone 15', 5, 1, 1, '2026-01-01')")
