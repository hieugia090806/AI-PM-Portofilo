"""Tests for Day 25. Run: python -m pytest -v"""
import sqlite3
from pathlib import Path

import pytest

from sqlcheck import fresh_db, run_script

DAY = Path(__file__).parent
ORDER = ["trigger_reduce_stock", "price_audit", "verified_reviews_only", "place_order_transaction", "rollback_mistake"]


def db_after(name):
    conn = fresh_db(DAY)
    conn.isolation_level = None          # let your BEGIN / COMMIT / ROLLBACK control transactions
    for block in ORDER[: ORDER.index(name) + 1]:
        run_script(conn, DAY, block)
    return conn


def stock(conn, pid):
    return conn.execute("SELECT stock FROM products WHERE product_id = ?", (pid,)).fetchone()[0]


def test_trigger_reduces_stock():
    conn = db_after("trigger_reduce_stock")
    before = stock(conn, 9)
    conn.execute("INSERT INTO order_items VALUES (1, 9, 2, 450000, 0)")
    assert stock(conn, 9) == before - 2


def test_overselling_is_blocked():
    conn = db_after("trigger_reduce_stock")
    before = stock(conn, 9)
    with pytest.raises(sqlite3.IntegrityError):
        conn.execute("INSERT INTO order_items VALUES (1, 9, ?, 450000, 0)", (before + 1,))
    assert stock(conn, 9) == before
    assert conn.execute("SELECT COUNT(*) FROM order_items WHERE order_id = 1 AND product_id = 9").fetchone()[0] == 0


def test_price_audit():
    conn = db_after("price_audit")
    conn.execute("UPDATE products SET price = price + 10000 WHERE category_id = 11")
    conn.execute("UPDATE products SET price = price WHERE category_id = 12")          # no real change
    conn.execute("UPDATE products SET stock = stock + 1 WHERE product_id = 1")        # not a price update
    rows = conn.execute("SELECT product_id, new_price - old_price FROM price_audit ORDER BY product_id").fetchall()
    books = [r[0] for r in conn.execute("SELECT product_id FROM products WHERE category_id = 11 ORDER BY 1")]
    assert rows == [(pid, 10000) for pid in books]


def test_verified_reviews():
    conn = db_after("verified_reviews_only")
    buyer, product = conn.execute("""SELECT o.customer_id, oi.product_id FROM orders o
        JOIN order_items oi ON oi.order_id = o.order_id WHERE o.status = 'delivered' LIMIT 1""").fetchone()
    conn.execute("INSERT INTO reviews (product_id, customer_id, rating, created_at) VALUES (?, ?, 5, '2026-06-30')",
                 (product, buyer))
    with pytest.raises(sqlite3.IntegrityError, match="review requires a delivered purchase"):
        conn.execute("INSERT INTO reviews (product_id, customer_id, rating, created_at) "
                     "VALUES (36, 7, 1, '2026-06-30')")     # customer 7 never ordered anything


def test_place_order_transaction():
    before = stock(fresh_db(DAY), 10)
    conn = db_after("place_order_transaction")
    assert conn.execute("SELECT customer_id, status, channel FROM orders WHERE order_id = 301").fetchone() == (5, "pending", "web")
    assert conn.execute("SELECT quantity FROM order_items WHERE order_id = 301").fetchall() == [(2,)]
    assert conn.execute("SELECT amount FROM payments WHERE order_id = 301").fetchone() == (595000,)
    assert stock(conn, 10) == before - 2, "the stock trigger should have fired"
    assert not conn.in_transaction, "COMMIT the transaction"


def test_rollback_mistake():
    original = fresh_db(DAY).execute("SELECT SUM(price) FROM products").fetchone()[0]
    conn = db_after("rollback_mistake")
    assert conn.execute("SELECT SUM(price) FROM products").fetchone()[0] == original
    assert conn.execute("SELECT COUNT(*) FROM price_audit").fetchone()[0] == 0
    assert not conn.in_transaction
