"""Tests for Day 22. Run: python -m pytest -v"""
import pytest

from notes_db import (
    add_note,
    connect,
    delete_note,
    get_note,
    init_db,
    list_notes,
    notes_by_tag,
    search_notes,
    tag_counts,
    update_note,
)


@pytest.fixture
def conn():
    connection = connect(":memory:")
    init_db(connection)
    yield connection
    connection.close()


@pytest.fixture
def filled(conn):
    add_note(conn, "Regex cheatsheet", r"\d digit", tags=["Python", "regex", "python "])
    add_note(conn, "SQL joins", "INNER vs LEFT JOIN", tags=["sql"])
    add_note(conn, "Generators", "yield is lazy", tags=["python"])
    return conn


def test_init_db_creates_tables(conn):
    names = {r["name"] for r in conn.execute("SELECT name FROM sqlite_master WHERE type='table'")}
    assert {"notes", "tags", "note_tags"} <= names
    init_db(conn)  # running twice must not fail


def test_add_and_get(conn):
    note_id = add_note(conn, "  Hello ", "world", tags=["B", "a", "b"])
    note = get_note(conn, note_id)
    assert note["id"] == note_id
    assert (note["title"], note["body"], note["tags"]) == ("Hello", "world", ["a", "b"])
    assert note["created_at"]
    assert get_note(conn, 999) is None


def test_add_note_requires_title(conn):
    with pytest.raises(ValueError):
        add_note(conn, "   ")
    assert list_notes(conn) == []


def test_tags_are_shared_not_duplicated(filled):
    count = filled.execute("SELECT COUNT(*) FROM tags").fetchone()[0]
    assert count == 3                                   # python, regex, sql


def test_list_notes_newest_first(filled):
    assert [n["title"] for n in list_notes(filled)] == ["Generators", "SQL joins", "Regex cheatsheet"]


def test_search(filled):
    assert [n["title"] for n in search_notes(filled, "JOIN")] == ["SQL joins"]
    assert [n["title"] for n in search_notes(filled, "e")] == ["Generators", "SQL joins", "Regex cheatsheet"]
    assert search_notes(filled, "xyz") == []


def test_search_is_safe_from_injection(filled):
    assert search_notes(filled, "' OR 1=1 --") == []
    assert len(list_notes(filled)) == 3


def test_update(filled):
    assert update_note(filled, 2, body="Joins in INF10025") is True
    note = get_note(filled, 2)
    assert (note["title"], note["body"]) == ("SQL joins", "Joins in INF10025")
    assert update_note(filled, 2, title="SQL JOINs") is True
    assert get_note(filled, 2)["title"] == "SQL JOINs"
    assert update_note(filled, 999, title="x") is False


def test_delete_cascades(filled):
    assert delete_note(filled, 1) is True
    assert delete_note(filled, 1) is False
    links = filled.execute("SELECT COUNT(*) FROM note_tags WHERE note_id = 1").fetchone()[0]
    assert links == 0


def test_notes_by_tag(filled):
    assert [n["title"] for n in notes_by_tag(filled, "PYTHON")] == ["Generators", "Regex cheatsheet"]
    assert notes_by_tag(filled, "nope") == []


def test_tag_counts(filled):
    assert tag_counts(filled) == [("python", 2), ("regex", 1), ("sql", 1)]
    delete_note(filled, 2)
    assert tag_counts(filled) == [("python", 2), ("regex", 1)]
