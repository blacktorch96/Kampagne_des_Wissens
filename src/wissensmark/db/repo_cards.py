"""Persistenz für Karteikarten (cards): Matching über external_id, sonst Hash+Raum."""

from __future__ import annotations

import sqlite3

from wissensmark.db.repo_common import require_id


def get_card_by_external_id(connection: sqlite3.Connection, external_id: str) -> sqlite3.Row | None:
    """Liefert eine Karte über ihre stabile externe ID, unabhängig vom Raum."""
    cursor = connection.execute("SELECT * FROM cards WHERE external_id = ?", (external_id,))
    return cursor.fetchone()


def get_card_by_room_and_hash(
    connection: sqlite3.Connection, room_id: int, content_hash: str
) -> sqlite3.Row | None:
    """Liefert eine ID-lose Karte im selben Raum mit identischem Content-Hash."""
    cursor = connection.execute(
        """SELECT * FROM cards
           WHERE room_id = ? AND content_hash = ? AND external_id IS NULL AND status != 'archived'""",
        (room_id, content_hash),
    )
    return cursor.fetchone()


def get_cards_by_room(connection: sqlite3.Connection, room_id: int) -> list[sqlite3.Row]:
    """Liefert alle nicht archivierten Karten eines Raums."""
    cursor = connection.execute(
        "SELECT * FROM cards WHERE room_id = ? AND status != 'archived'", (room_id,)
    )
    return cursor.fetchall()


def get_cards_by_area(connection: sqlite3.Connection, area_id: int) -> list[sqlite3.Row]:
    """Liefert alle nicht archivierten Karten eines Gebiets, über alle Räume hinweg (Fallback-Pool)."""
    cursor = connection.execute(
        """SELECT cards.* FROM cards
           JOIN rooms ON rooms.id = cards.room_id
           WHERE rooms.area_id = ? AND cards.status != 'archived'""",
        (area_id,),
    )
    return cursor.fetchall()


def get_card_by_id(connection: sqlite3.Connection, card_id: int) -> sqlite3.Row | None:
    """Liefert eine einzelne Karte über ihre ID."""
    cursor = connection.execute("SELECT * FROM cards WHERE id = ?", (card_id,))
    return cursor.fetchone()


def insert_card(connection: sqlite3.Connection, *, room_id: int, fields: dict, now: str) -> int:
    """Legt eine neue Karte an, gibt die Karten-ID zurück."""
    cursor = connection.execute(
        """INSERT INTO cards (room_id, external_id, status, front, back, origin, content_hash, created_at, updated_at)
           VALUES (?, ?, ?, ?, ?, 'markdown', ?, ?, ?)""",
        (room_id, fields["external_id"], fields["status"], fields["front"], fields["back"], fields["content_hash"], now, now),
    )
    return require_id(cursor)


def update_card(connection: sqlite3.Connection, *, card_id: int, room_id: int, fields: dict, now: str) -> None:
    """Aktualisiert eine bestehende Karte anhand ihrer ID, behält die ID (und damit den Verlauf)."""
    connection.execute(
        """UPDATE cards SET room_id = ?, external_id = ?, status = ?, front = ?, back = ?,
             content_hash = ?, updated_at = ?
           WHERE id = ?""",
        (room_id, fields["external_id"], fields["status"], fields["front"], fields["back"], fields["content_hash"], now, card_id),
    )
