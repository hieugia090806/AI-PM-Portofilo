# Day 22: SQLite Notes App 🗒️ (Phase 2 milestone)

> **Phase 2: Intermediate** · Level: Intermediate+ · Time: about 2 hours

## What you will build

A notes app backed by a real SQL database (SQLite, built into Python, no install needed). Notes can have many tags and a tag can belong to many notes, so you will model a **many-to-many** relationship. This connects directly to what you study in INF10025.

```
notes (id, title, body, created_at)
tags (id, name UNIQUE)
note_tags (note_id → notes.id, tag_id → tags.id)   ← the many-to-many link table
```

```python
>>> conn = connect(":memory:")
>>> init_db(conn)
>>> add_note(conn, "Regex cheatsheet", "\\d digit, \\w word", tags=["python", "regex"])
1
>>> tag_counts(conn)
[('python', 1), ('regex', 1)]
```

## Concepts you will learn

| Concept | Quick example |
|---------|---------------|
| `sqlite3.connect` | `":memory:"` for a temporary DB, or a file name |
| `conn.execute` and `cursor.fetchone()/fetchall()` | Run SQL and read rows |
| **Parameterised queries** | `conn.execute("... WHERE id = ?", (note_id,))`. Never use f-strings in SQL (SQL injection!) |
| `row_factory = sqlite3.Row` | Access columns by name: `row["title"]` |
| Transactions | `with conn:` commits on success and rolls back on error |
| `cursor.lastrowid` / `cursor.rowcount` | The new id / how many rows changed |
| Foreign keys and `ON DELETE CASCADE` | `PRAGMA foreign_keys = ON` |
| `JOIN`, `GROUP BY`, `LIKE` | Combine tables, aggregate, search |
| `INSERT OR IGNORE` | Skip rows that would break a `UNIQUE` rule |

## Your tasks (in `notes_db.py`)

1. `connect(path=":memory:")` (given) and `init_db(conn)`: create the three tables from `SCHEMA` (given, read it!).
2. `add_note(conn, title, body="", tags=())`: empty title raises `ValueError`; tags are stripped, lower cased and de-duplicated; everything runs in **one transaction**; return the new id.
3. `get_note(conn, note_id)`: a dict `{"id", "title", "body", "created_at", "tags"}` (tags sorted) or `None`.
4. `list_notes(conn)`: all notes as dicts (same shape), newest id first.
5. `search_notes(conn, keyword)`: notes whose title **or** body contains the keyword (case insensitive), newest first. Use `LIKE` with a parameter.
6. `update_note(conn, note_id, title=None, body=None)`: only change what is given; return `True` if a row changed.
7. `delete_note(conn, note_id)`: return `True` if deleted. Its `note_tags` rows must disappear too (cascade).
8. `notes_by_tag(conn, tag)`: notes having that tag, newest first.
9. `tag_counts(conn)`: `[(tag, number of notes), ...]` most used first, ties by name; tags with zero notes are not listed.

## How to check your work

```bash
cd "Day22 - SQLite Notes App"
python -m pytest -v
python notes_db.py
```

You can open the generated `notes.db` with [DB Browser for SQLite](https://sqlitebrowser.org) or the SQLite extension in VS Code.

<details>
<summary>💡 Hints</summary>

* `conn.executescript(SCHEMA)` runs several statements at once.
* Tag insert: `INSERT OR IGNORE INTO tags(name) VALUES (?)`, then `SELECT id FROM tags WHERE name = ?`.
* Search: `"... WHERE title LIKE ? OR body LIKE ?", (f"%{keyword}%", f"%{keyword}%")`. SQLite's `LIKE` is already case insensitive for ASCII.
* Write one private helper `_note_dict(conn, row)` that adds the tags and reuse it everywhere.

</details>

## Stretch goals ⭐

1. Add a tiny CLI with `argparse` (Day 21): `notes add/list/search/tag`.
2. Use SQLite's full text search (`CREATE VIRTUAL TABLE ... USING fts5`) for better search.
3. Rewrite the data layer with SQLAlchemy and compare the code.

## Self-check questions

* Show how `f"SELECT * FROM notes WHERE title = '{title}'"` can be attacked. Why do `?` placeholders fix it?
* What does `with conn:` do when an exception happens halfway through `add_note`?
* Why do we need a third table for tags instead of a `tags` text column in `notes`?

## Phase 2 review ✅

You should now be comfortable with: files and `pathlib`, `csv` and `json`, exceptions and custom errors, modules and packages, comprehensions and `collections`, classes, inheritance, dataclasses, enums, regex, `datetime`, `argparse` and SQL with `sqlite3`.
