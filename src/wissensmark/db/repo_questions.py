"""Persistenz für Fragen (questions): Matching über external_id, sonst Hash+Raum."""

from __future__ import annotations

import sqlite3

from wissensmark.db.repo_common import require_id


def get_question_by_external_id(connection: sqlite3.Connection, external_id: str) -> sqlite3.Row | None:
    """Liefert eine Frage über ihre stabile externe ID, unabhängig vom Raum."""
    cursor = connection.execute("SELECT * FROM questions WHERE external_id = ?", (external_id,))
    return cursor.fetchone()


def get_question_by_room_and_hash(
    connection: sqlite3.Connection, room_id: int, content_hash: str
) -> sqlite3.Row | None:
    """Liefert eine ID-lose Frage im selben Raum mit identischem Content-Hash."""
    cursor = connection.execute(
        """SELECT * FROM questions
           WHERE room_id = ? AND content_hash = ? AND external_id IS NULL AND status != 'archived'""",
        (room_id, content_hash),
    )
    return cursor.fetchone()


def get_questions_by_room(connection: sqlite3.Connection, room_id: int) -> list[sqlite3.Row]:
    """Liefert alle nicht archivierten Fragen eines Raums."""
    cursor = connection.execute(
        "SELECT * FROM questions WHERE room_id = ? AND status != 'archived'", (room_id,)
    )
    return cursor.fetchall()


def insert_question(connection: sqlite3.Connection, *, room_id: int, fields: dict, now: str) -> int:
    """Legt eine neue Frage an, gibt die Frage-ID zurück."""
    cursor = connection.execute(
        """INSERT INTO questions
           (room_id, external_id, qtype, status, question, options_json, answer, unit, tolerance,
            difficulty, tags, hint, explanation, origin, content_hash, created_at, updated_at)
           VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 'markdown', ?, ?, ?)""",
        (
            room_id,
            fields["external_id"],
            fields["qtype"],
            fields["status"],
            fields["question"],
            fields["options_json"],
            fields["answer"],
            fields["unit"],
            fields["tolerance"],
            fields["difficulty"],
            fields["tags"],
            fields["hint"],
            fields["explanation"],
            fields["content_hash"],
            now,
            now,
        ),
    )
    return require_id(cursor)


def update_question(connection: sqlite3.Connection, *, question_id: int, room_id: int, fields: dict, now: str) -> None:
    """Aktualisiert eine bestehende Frage anhand ihrer ID, behält die ID (und damit den Verlauf)."""
    connection.execute(
        """UPDATE questions SET
             room_id = ?, external_id = ?, qtype = ?, status = ?, question = ?, options_json = ?,
             answer = ?, unit = ?, tolerance = ?, difficulty = ?, tags = ?, hint = ?, explanation = ?,
             content_hash = ?, updated_at = ?
           WHERE id = ?""",
        (
            room_id,
            fields["external_id"],
            fields["qtype"],
            fields["status"],
            fields["question"],
            fields["options_json"],
            fields["answer"],
            fields["unit"],
            fields["tolerance"],
            fields["difficulty"],
            fields["tags"],
            fields["hint"],
            fields["explanation"],
            fields["content_hash"],
            now,
            question_id,
        ),
    )


def count_active_questions_for_area(connection: sqlite3.Connection, area_id: int) -> int:
    """Zählt aktive Fragen (MC + Rechenaufgaben) über alle Räume eines Gebiets (Boss-Pool)."""
    cursor = connection.execute(
        """SELECT COUNT(*) FROM questions
           JOIN rooms ON rooms.id = questions.room_id
           WHERE rooms.area_id = ? AND questions.status = 'active'""",
        (area_id,),
    )
    return cursor.fetchone()[0]


def get_active_questions_by_type(connection: sqlite3.Connection, room_id: int, qtype: str) -> list[sqlite3.Row]:
    """Liefert aktive Fragen eines Raums, gefiltert nach Typ (multiple_choice/calculation)."""
    cursor = connection.execute(
        "SELECT * FROM questions WHERE room_id = ? AND status = 'active' AND qtype = ?",
        (room_id, qtype),
    )
    return cursor.fetchall()


def get_active_questions_for_area_by_type(connection: sqlite3.Connection, area_id: int, qtype: str) -> list[sqlite3.Row]:
    """Liefert aktive Fragen eines gesamten Gebiets (über alle Räume), gefiltert nach Typ (Bosskampf-Pool)."""
    cursor = connection.execute(
        """SELECT questions.* FROM questions
           JOIN rooms ON rooms.id = questions.room_id
           WHERE rooms.area_id = ? AND questions.status = 'active' AND questions.qtype = ?""",
        (area_id, qtype),
    )
    return cursor.fetchall()


def get_question_by_id(connection: sqlite3.Connection, question_id: int) -> sqlite3.Row | None:
    """Liefert eine einzelne Frage über ihre ID."""
    cursor = connection.execute("SELECT * FROM questions WHERE id = ?", (question_id,))
    return cursor.fetchone()


def get_questions_by_statuses(connection: sqlite3.Connection, statuses: list[str]) -> list[sqlite3.Row]:
    """Liefert Fragen mit einem der angegebenen Status samt Gebiets-/Raumkontext (Review-Ansicht, P9)."""
    placeholders = ",".join("?" for _ in statuses)
    cursor = connection.execute(
        f"""SELECT questions.*, rooms.title AS room_title, areas.title AS area_title
            FROM questions
            JOIN rooms ON rooms.id = questions.room_id
            JOIN areas ON areas.id = rooms.area_id
            WHERE questions.status IN ({placeholders})
            ORDER BY questions.updated_at DESC""",
        statuses,
    )
    return cursor.fetchall()


def update_question_status(connection: sqlite3.Connection, question_id: int, status: str, now: str) -> None:
    """Setzt den Status einer Frage nach fachlicher Prüfung (Review-Ansicht, P9)."""
    connection.execute("UPDATE questions SET status = ?, updated_at = ? WHERE id = ?", (status, now, question_id))
