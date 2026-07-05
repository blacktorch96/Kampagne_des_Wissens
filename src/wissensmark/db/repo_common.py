"""Gemeinsame Hilfsfunktionen für die Repository-Module.

Welche IDs archiviert werden, entscheidet ausschließlich importer/pipeline_build.py
(read-only, Teil der Vorschau). Diese Funktionen führen nur noch die bereits
getroffene Entscheidung aus - keine doppelte Logik zwischen Vorschau und Übernahme.
"""

from __future__ import annotations

import sqlite3


def mark_is_archived(connection: sqlite3.Connection, table: str, ids: list[int]) -> None:
    """Setzt is_archived=1 für die angegebenen IDs (Regionen/Gebiete/Räume)."""
    for row_id in ids:
        connection.execute(f"UPDATE {table} SET is_archived = 1 WHERE id = ?", (row_id,))


def mark_status_archived(connection: sqlite3.Connection, table: str, ids: list[int]) -> None:
    """Setzt status='archived' für die angegebenen IDs (Fragen/Karten)."""
    for row_id in ids:
        connection.execute(f"UPDATE {table} SET status = 'archived' WHERE id = ?", (row_id,))


def require_id(cursor: sqlite3.Cursor) -> int:
    """Gibt lastrowid als int zurück; sqlite3 liefert nach INSERT immer eine ID."""
    assert cursor.lastrowid is not None
    return cursor.lastrowid
