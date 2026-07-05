"""Persistenz für Gebiete (areas), identifiziert über order_index innerhalb der Region."""

from __future__ import annotations

import sqlite3

from wissensmark.db.repo_common import require_id


def get_areas_by_region(connection: sqlite3.Connection, region_id: int) -> list[sqlite3.Row]:
    """Liefert alle nicht archivierten Gebiete einer Region, sortiert nach order_index."""
    cursor = connection.execute(
        "SELECT * FROM areas WHERE region_id = ? AND is_archived = 0 ORDER BY order_index",
        (region_id,),
    )
    return cursor.fetchall()


def get_area_by_position(
    connection: sqlite3.Connection, region_id: int, order_index: int
) -> sqlite3.Row | None:
    """Liefert das Gebiet an einer bestimmten Position innerhalb der Region."""
    cursor = connection.execute(
        "SELECT * FROM areas WHERE region_id = ? AND order_index = ?", (region_id, order_index)
    )
    return cursor.fetchone()


def get_area_by_id(connection: sqlite3.Connection, area_id: int) -> sqlite3.Row | None:
    """Liefert ein einzelnes, nicht archiviertes Gebiet über seine ID."""
    cursor = connection.execute("SELECT * FROM areas WHERE id = ? AND is_archived = 0", (area_id,))
    return cursor.fetchone()


def update_area_progress(
    connection: sqlite3.Connection,
    *,
    area_id: int,
    base_stability: int,
    active_pressure: int,
    last_success_at: str | None,
    main_status: str,
    secured_at: str | None = None,
) -> None:
    """Schreibt das Ergebnis einer Lerneinheit in Stabilität/Druck/Zeitstempel/Status eines Gebiets.

    secured_at wird nur beim frischen Sichern übergeben (COALESCE erhält den
    bestehenden Wert sonst, analog zu last_success_at).
    """
    connection.execute(
        """UPDATE areas SET base_stability = ?, active_pressure = ?, last_success_at = COALESCE(?, last_success_at),
             main_status = ?, secured_at = COALESCE(?, secured_at)
           WHERE id = ?""",
        (base_stability, active_pressure, last_success_at, main_status, secured_at, area_id),
    )


def upsert_area(
    connection: sqlite3.Connection,
    *,
    existing_id: int | None,
    region_id: int,
    order_index: int,
    title: str,
    game_name: str | None,
    boss_name: str | None,
) -> int:
    """Legt ein Gebiet an oder aktualisiert Titel/Spielmetadaten, gibt die Gebiet-ID zurück."""
    if existing_id is None:
        cursor = connection.execute(
            "INSERT INTO areas (region_id, title, game_name, boss_name, order_index) VALUES (?, ?, ?, ?, ?)",
            (region_id, title, game_name, boss_name, order_index),
        )
        return require_id(cursor)
    connection.execute(
        "UPDATE areas SET title = ?, game_name = ?, boss_name = ?, is_archived = 0 WHERE id = ?",
        (title, game_name, boss_name, existing_id),
    )
    return existing_id
