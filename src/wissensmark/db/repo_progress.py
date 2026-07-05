"""Persistenz für Lerneinheiten-Sessions und Antworten (unit_sessions, answers)."""

from __future__ import annotations

import sqlite3

from wissensmark.db.repo_common import require_id


def create_session(
    connection: sqlite3.Connection, *, unit_type: str, area_id: int, room_id: int | None, now: str
) -> int:
    """Legt eine neue, noch nicht abgeschlossene Lerneinheiten-Session an."""
    cursor = connection.execute(
        "INSERT INTO unit_sessions (unit_type, area_id, room_id, started_at) VALUES (?, ?, ?, ?)",
        (unit_type, area_id, room_id, now),
    )
    return require_id(cursor)


def finish_session(
    connection: sqlite3.Connection,
    *,
    session_id: int,
    result_category: str,
    score_correct: int,
    score_total: int,
    stability_delta: int,
    pressure_delta: int,
    now: str,
) -> None:
    """Schließt eine Session mit ihrem Ergebnis ab."""
    connection.execute(
        """UPDATE unit_sessions SET
             finished_at = ?, result_category = ?, score_correct = ?, score_total = ?,
             stability_delta = ?, pressure_delta = ?
           WHERE id = ?""",
        (now, result_category, score_correct, score_total, stability_delta, pressure_delta, session_id),
    )


def record_answer(
    connection: sqlite3.Connection,
    *,
    session_id: int,
    question_id: int | None,
    card_id: int | None,
    given_answer: str | None,
    is_correct: bool | None,
    self_rating: str | None,
    now: str,
) -> None:
    """Speichert eine einzelne Antwort (Frage oder Karte) innerhalb einer Session."""
    connection.execute(
        """INSERT INTO answers
             (session_id, question_id, card_id, given_answer, is_correct, self_rating, answered_at)
           VALUES (?, ?, ?, ?, ?, ?, ?)""",
        (session_id, question_id, card_id, given_answer, is_correct, self_rating, now),
    )


def get_recently_answered_question_ids(connection: sqlite3.Connection, room_id: int, limit: int = 10) -> set[int]:
    """Liefert die zuletzt beantworteten Fragen-IDs eines Raums (für die Rotation)."""
    cursor = connection.execute(
        """SELECT DISTINCT question_id FROM answers
           WHERE question_id IN (SELECT id FROM questions WHERE room_id = ?)
           ORDER BY answered_at DESC LIMIT ?""",
        (room_id, limit),
    )
    return {row["question_id"] for row in cursor.fetchall()}


def get_recently_answered_card_ids(connection: sqlite3.Connection, room_id: int, limit: int = 10) -> set[int]:
    """Liefert die zuletzt abgefragten Karten-IDs eines Raums (für die Rotation)."""
    cursor = connection.execute(
        """SELECT DISTINCT card_id FROM answers
           WHERE card_id IN (SELECT id FROM cards WHERE room_id = ?)
           ORDER BY answered_at DESC LIMIT ?""",
        (room_id, limit),
    )
    return {row["card_id"] for row in cursor.fetchall()}


def count_successful_sessions_since(connection: sqlite3.Connection, area_id: int, since_iso: str) -> int:
    """Zählt abgeschlossene erfolgreiche Sessions eines Gebiets nach einem Zeitpunkt (für Befestigen/Meistern)."""
    cursor = connection.execute(
        """SELECT COUNT(*) FROM unit_sessions
           WHERE area_id = ? AND finished_at > ? AND result_category IN ('triumph', 'erfolg')""",
        (area_id, since_iso),
    )
    return cursor.fetchone()[0]
