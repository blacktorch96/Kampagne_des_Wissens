"""Tests für db/bootstrap.py: automatisches Anlegen der Datenbank bei Bedarf."""

import sqlite3

from wissensmark.db.bootstrap import ensure_database
from wissensmark.db.schema import SCHEMA_VERSION, get_schema_version


def test_ensure_database_creates_file_and_schema_if_missing(tmp_path):
    """Ohne existierende Datei wird die Datenbank samt Schema neu angelegt."""
    db_path = tmp_path / "sub" / "wissensmark.sqlite"
    assert not db_path.exists()

    ensure_database(db_path)

    assert db_path.exists()
    connection = sqlite3.connect(db_path)
    assert get_schema_version(connection) == SCHEMA_VERSION
    connection.close()


def test_ensure_database_is_idempotent_and_keeps_existing_data(tmp_path):
    """Ein erneuter Aufruf auf einer bereits existierenden Datenbank verändert vorhandene Daten nicht."""
    db_path = tmp_path / "wissensmark.sqlite"
    ensure_database(db_path)

    connection = sqlite3.connect(db_path)
    connection.execute(
        "INSERT INTO regions (title, source_file, created_at, updated_at) VALUES (?, ?, ?, ?)",
        ("Testregion", "test.md", "2026-01-01", "2026-01-01"),
    )
    connection.commit()
    connection.close()

    ensure_database(db_path)

    connection = sqlite3.connect(db_path)
    row = connection.execute("SELECT title FROM regions").fetchone()
    assert row[0] == "Testregion"
    connection.close()
