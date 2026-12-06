"""Day 22: SQLite Notes App. Fill in every TODO, then run: python -m pytest -v"""
import sqlite3

SCHEMA = """
CREATE TABLE IF NOT EXISTS notes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    body TEXT NOT NULL DEFAULT '',
    created_at TEXT NOT NULL DEFAULT (datetime('now'))
);
CREATE TABLE IF NOT EXISTS tags (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL UNIQUE
);
CREATE TABLE IF NOT EXISTS note_tags (
    note_id INTEGER NOT NULL REFERENCES notes(id) ON DELETE CASCADE,
    tag_id INTEGER NOT NULL REFERENCES tags(id) ON DELETE CASCADE,
    PRIMARY KEY (note_id, tag_id)
);
"""


def connect(path=":memory:"):
    """Open a connection with named rows and foreign keys enabled (given)."""
    conn = sqlite3.connect(path)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def init_db(conn):
    # TODO: run SCHEMA
    raise NotImplementedError("TODO: implement this")


pass


def add_note(conn, title, body="", tags=()):
    """Insert a note with tags in one transaction. Return the new note id."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def get_note(conn, note_id):
    """Return a note dict with sorted tags, or None."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def list_notes(conn):
    """Return all notes, newest id first."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def search_notes(conn, keyword):
    """Notes whose title or body contains keyword (case insensitive), newest first."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def update_note(conn, note_id, title=None, body=None):
    """Update only the given fields. Return True if a row changed."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def delete_note(conn, note_id):
    """Delete a note (its tag links go too). Return True if deleted."""
    # TODO
    raise NotImplementedError("TODO: implement this")


def notes_by_tag(conn, tag):
    """Return notes having tag, newest first."""
    # TODO: JOIN notes, note_tags and tags
    raise NotImplementedError("TODO: implement this")


def tag_counts(conn):
    """Return [(tag, count), ...] most used first, ties by name. Skip unused tags."""
    # TODO: GROUP BY
    raise NotImplementedError("TODO: implement this")


if __name__ == "__main__":
    conn = connect("notes.db")
    init_db(conn)
    if not list_notes(conn):
        add_note(conn, "Regex cheatsheet", r"\d digit, \w word", tags=["python", "regex"])
        add_note(conn, "SQL joins", "INNER vs LEFT JOIN", tags=["sql", "INF10025"])
        add_note(conn, "Generators", "yield makes lazy sequences", tags=["python"])
    for note in list_notes(conn):
        print(f"#{note['id']} {note['title']:<20} {', '.join(note['tags'])}")
    print(tag_counts(conn))
