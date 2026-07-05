"""Persistenz für Räume (rooms), identifiziert über order_index innerhalb des Gebiets."""

from __future__ import annotations

import sqlite3

from wissensmark.db.repo_common import require_id


def get_rooms_by_area(connection: sqlite3.Connection, area_id: int) -> list[sqlite3.Row]:
    """Liefert alle nicht archivierten Räume eines Gebiets, sortiert nach order_index."""
    cursor = connection.execute(
        "SELECT * FROM rooms WHERE area_id = ? AND is_archived = 0 ORDER BY order_index", (area_id,)
    )
    return cursor.fetchall()


def get_room_by_position(
    connection: sqlite3.Connection, area_id: int, order_index: int
) -> sqlite3.Row | None:
    """Liefert den Raum an einer bestimmten Position innerhalb des Gebiets."""
    cursor = connection.execute(
        "SELECT * FROM rooms WHERE area_id = ? AND order_index = ?", (area_id, order_index)
    )
    return cursor.fetchone()


def upsert_room(
    connection: sqlite3.Connection,
    *,
    existing_id: int | None,
    area_id: int,
    order_index: int,
    title: str,
    game_name: str | None,
    encounter_name: str | None,
    preferred_unit: str | None,
) -> int:
    """Legt einen Raum an oder aktualisiert Titel/Spielmetadaten, gibt die Raum-ID zurück."""
    if existing_id is None:
        cursor = connection.execute(
            """INSERT INTO rooms (area_id, title, game_name, encounter_name, preferred_unit, order_index)
               VALUES (?, ?, ?, ?, ?, ?)""",
            (area_id, title, game_name, encounter_name, preferred_unit, order_index),
        )
        return require_id(cursor)
    connection.execute(
        """UPDATE rooms SET title = ?, game_name = ?, encounter_name = ?, preferred_unit = ?, is_archived = 0
           WHERE id = ?""",
        (title, game_name, encounter_name, preferred_unit, existing_id),
    )
    return existing_id


def count_completed_rooms_for_area(connection: sqlite3.Connection, area_id: int) -> int:
    """Zählt abgeschlossene, nicht archivierte Räume eines Gebiets (für die Boss-Freischaltung)."""
    cursor = connection.execute(
        "SELECT COUNT(*) FROM rooms WHERE area_id = ? AND is_archived = 0 AND is_completed = 1",
        (area_id,),
    )
    return cursor.fetchone()[0]


def count_rooms_for_area(connection: sqlite3.Connection, area_id: int) -> int:
    """Zählt alle nicht archivierten Räume eines Gebiets (für die Boss-Freischaltung: 'alle Räume abgeschlossen')."""
    cursor = connection.execute(
        "SELECT COUNT(*) FROM rooms WHERE area_id = ? AND is_archived = 0",
        (area_id,),
    )
    return cursor.fetchone()[0]


def get_room_by_id(connection: sqlite3.Connection, room_id: int) -> sqlite3.Row | None:
    """Liefert einen einzelnen, nicht archivierten Raum über seine ID."""
    cursor = connection.execute("SELECT * FROM rooms WHERE id = ? AND is_archived = 0", (room_id,))
    return cursor.fetchone()


def mark_room_completed(connection: sqlite3.Connection, room_id: int) -> None:
    """Markiert einen Raum als abgeschlossen (bleibt es dauerhaft, siehe 01_spielmechaniken.md)."""
    connection.execute("UPDATE rooms SET is_completed = 1 WHERE id = ?", (room_id,))
