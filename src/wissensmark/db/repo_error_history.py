"""Fehlerhistorie für den Fehlerpfad: frühere Fehler eines Gebiets, jüngste zuerst.

Eine Antwort gilt als Fehler, wenn is_correct=0 oder self_rating in
('unsicher','nicht_gewusst') (Umsetzungsplan Abschnitt 4). "Bereits gelöst"
heißt: die jüngste Antwort zu dieser Frage war zwischenzeitlich richtig.
"""

from __future__ import annotations

import sqlite3

_ERROR_ANSWERS_FOR_AREA = """
SELECT answers.* FROM answers
JOIN questions ON questions.id = answers.question_id
JOIN rooms ON rooms.id = questions.room_id
WHERE rooms.area_id = ?
  AND (answers.is_correct = 0 OR answers.self_rating IN ('unsicher', 'nicht_gewusst'))
ORDER BY answers.answered_at DESC
"""

_LATEST_ANSWER_PER_QUESTION = """
SELECT question_id, is_correct FROM answers
WHERE question_id IS NOT NULL AND question_id IN (
    SELECT id FROM questions WHERE room_id IN (SELECT id FROM rooms WHERE area_id = ?)
)
ORDER BY answered_at ASC
"""


def get_error_answers_for_area(connection: sqlite3.Connection, area_id: int) -> list[sqlite3.Row]:
    """Liefert alle Fehler-Antworten eines Gebiets, jüngste zuerst."""
    cursor = connection.execute(_ERROR_ANSWERS_FOR_AREA, (area_id,))
    return cursor.fetchall()


def get_resolved_question_ids(connection: sqlite3.Connection, area_id: int) -> set[int]:
    """Liefert Fragen-IDs, deren jüngste Antwort in diesem Gebiet richtig war (bereits gelöst)."""
    cursor = connection.execute(_LATEST_ANSWER_PER_QUESTION, (area_id,))
    latest_by_question: dict[int, bool] = {}
    for row in cursor.fetchall():
        latest_by_question[row["question_id"]] = bool(row["is_correct"])
    return {question_id for question_id, correct in latest_by_question.items() if correct}
