"""Persistenz für Regionen (Struktur-Tabelle, oberste Ebene je Markdown-Datei)."""

from __future__ import annotations

import sqlite3

from wissensmark.db.repo_common import require_id


def get_region_by_source_file(connection: sqlite3.Connection, source_file: str) -> sqlite3.Row | None:
    """Liefert die Region zu einer Quelldatei, falls bereits importiert."""
    cursor = connection.execute("SELECT * FROM regions WHERE source_file = ?", (source_file,))
    return cursor.fetchone()


def upsert_region(
    connection: sqlite3.Connection,
    *,
    existing_id: int | None,
    source_file: str,
    title: str,
    game_name: str | None,
    unlock_mode: str,
    decay_mode: str,
    now: str,
) -> int:
    """Legt eine Region an oder aktualisiert sie, gibt die Region-ID zurück."""
    if existing_id is None:
        cursor = connection.execute(
            """INSERT INTO regions
               (title, game_name, source_file, unlock_mode, decay_mode, created_at, updated_at)
               VALUES (?, ?, ?, ?, ?, ?, ?)""",
            (title, game_name, source_file, unlock_mode, decay_mode, now, now),
        )
        return require_id(cursor)
    connection.execute(
        """UPDATE regions SET title = ?, game_name = ?, unlock_mode = ?, decay_mode = ?, updated_at = ?
           WHERE id = ?""",
        (title, game_name, unlock_mode, decay_mode, now, existing_id),
    )
    return existing_id
