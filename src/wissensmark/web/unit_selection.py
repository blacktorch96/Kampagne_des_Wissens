"""Wählt die Fragen/Karten für einen neuen Lerneinheiten-Durchlauf aus (DB + game/selection.py)."""

from __future__ import annotations

import sqlite3

from wissensmark.db.repo_cards import get_cards_by_area, get_cards_by_room
from wissensmark.db.repo_error_history import get_error_answers_for_area, get_resolved_question_ids
from wissensmark.db.repo_progress import get_recently_answered_card_ids, get_recently_answered_question_ids
from wissensmark.db.repo_questions import (
    get_active_questions_by_type,
    get_active_questions_for_area_by_type,
    get_question_by_id,
)
from wissensmark.game.rules_config import (
    BOSS_ERROR_SHARE_MAX,
    ENCOUNTER_QUESTIONS,
    FEHLERPFAD_QUESTIONS,
    KARTENRAST_CARDS,
    RECHENRAETSEL_MAX,
)
from wissensmark.game.selection import select_cards_with_area_fallback, select_error_history, select_rotated
from wissensmark.game.units.bosskampf import build_boss_mix


def select_for_encounter(connection: sqlite3.Connection, room_id: int) -> list[sqlite3.Row]:
    """Wählt bis zu ENCOUNTER_QUESTIONS aktive MC-Fragen eines Raums, Rotation nach zuletzt gesehen."""
    pool = get_active_questions_by_type(connection, room_id, "multiple_choice")
    recent = get_recently_answered_question_ids(connection, room_id)
    return select_rotated(pool, recent, ENCOUNTER_QUESTIONS)


def select_for_rechenraetsel(connection: sqlite3.Connection, room_id: int) -> list[sqlite3.Row]:
    """Wählt bis zu RECHENRAETSEL_MAX aktive Rechenaufgaben eines Raums."""
    pool = get_active_questions_by_type(connection, room_id, "calculation")
    recent = get_recently_answered_question_ids(connection, room_id)
    return select_rotated(pool, recent, RECHENRAETSEL_MAX)


def select_for_kartenrast(connection: sqlite3.Connection, room_id: int, area_id: int) -> list[sqlite3.Row]:
    """Wählt KARTENRAST_CARDS Karten, mit Gebiets-Fallback bei zu wenigen Raum-Karten."""
    room_cards = get_cards_by_room(connection, room_id)
    area_cards = get_cards_by_area(connection, area_id)
    recent = get_recently_answered_card_ids(connection, room_id)
    return select_cards_with_area_fallback(room_cards, area_cards, recent, KARTENRAST_CARDS)


def select_for_fehlerpfad(connection: sqlite3.Connection, area_id: int) -> list[sqlite3.Row]:
    """Wählt frühere Fehler eines Gebiets für den Fehlerpfad (jüngste zuerst, bereits gelöste nachrangig)."""
    error_answers = get_error_answers_for_area(connection, area_id)
    resolved = get_resolved_question_ids(connection, area_id)
    selected_answers = select_error_history(error_answers, resolved, FEHLERPFAD_QUESTIONS)

    question_ids: list[int] = []
    seen: set[int] = set()
    for answer in selected_answers:
        question_id = answer["question_id"]
        if question_id is not None and question_id not in seen:
            seen.add(question_id)
            question_ids.append(question_id)

    rows = (get_question_by_id(connection, question_id) for question_id in question_ids)
    return [row for row in rows if row is not None]


def select_for_bosskampf(connection: sqlite3.Connection, area_id: int) -> list[sqlite3.Row]:
    """Wählt den Fragenmix für den Bosskampf: Fehlerfragen, Rechenaufgaben, Rest MC (game/units/bosskampf.py)."""
    error_answers = get_error_answers_for_area(connection, area_id)
    resolved = get_resolved_question_ids(connection, area_id)
    selected_answers = select_error_history(error_answers, resolved, BOSS_ERROR_SHARE_MAX)

    error_question_ids: list[int] = []
    seen: set[int] = set()
    for answer in selected_answers:
        question_id = answer["question_id"]
        if question_id is not None and question_id not in seen:
            seen.add(question_id)
            error_question_ids.append(question_id)

    error_questions = [row for row in (get_question_by_id(connection, qid) for qid in error_question_ids) if row is not None]
    used_ids = {row["id"] for row in error_questions}

    calculation_questions = [
        row for row in get_active_questions_for_area_by_type(connection, area_id, "calculation") if row["id"] not in used_ids
    ]
    multiple_choice_questions = [
        row for row in get_active_questions_for_area_by_type(connection, area_id, "multiple_choice") if row["id"] not in used_ids
    ]
    return build_boss_mix(error_questions, calculation_questions, multiple_choice_questions)
