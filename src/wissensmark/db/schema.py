"""Schema-Orchestrierung: führt alle CREATE-Statements aus, verwaltet die Schemaversion."""

import sqlite3

from wissensmark.db import schema_content, schema_structure

SCHEMA_VERSION = 1

_ALL_STATEMENTS = schema_structure.STATEMENTS + schema_content.STATEMENTS


def create_schema(connection: sqlite3.Connection) -> None:
    """Legt alle Tabellen an (falls nicht vorhanden) und schreibt die Schemaversion in meta."""
    for statement in _ALL_STATEMENTS:
        connection.execute(statement)
    connection.execute(
        "INSERT OR REPLACE INTO meta (key, value) VALUES ('schema_version', ?)",
        (str(SCHEMA_VERSION),),
    )
    connection.commit()


def get_schema_version(connection: sqlite3.Connection) -> int | None:
    """Liest die aktuell gespeicherte Schemaversion aus der meta-Tabelle, falls vorhanden."""
    cursor = connection.execute("SELECT value FROM meta WHERE key = 'schema_version'")
    row = cursor.fetchone()
    return int(row[0]) if row else None
