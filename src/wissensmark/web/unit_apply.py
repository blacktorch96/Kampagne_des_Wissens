"""Wendet das Ergebnis einer abgeschlossenen Lerneinheit auf Gebiet und Raum an."""

from __future__ import annotations

import sqlite3

from wissensmark.clock import Clock
from wissensmark.db.repo_areas import get_area_by_id, update_area_progress
from wissensmark.db.repo_progress import finish_session
from wissensmark.db.repo_rooms import mark_room_completed
from wissensmark.game.pressure import apply_pressure_delta
from wissensmark.game.stability import apply_stability_delta
from wissensmark.game.units.base import SUCCESS_CATEGORIES, UnitOutcome
from wissensmark.web.unit_status_progress import next_main_status


def apply_unit_outcome(
    connection: sqlite3.Connection,
    *,
    session_id: int,
    area_id: int,
    room_id: int | None,
    unit_type: str,
    outcome: UnitOutcome,
    score_correct: int,
    score_total: int,
    clock: Clock,
) -> dict:
    """Schreibt Stabilität/Druck/Status fort, markiert den Raum ggf. als abgeschlossen.

    Gibt Vorher-/Nachher-Werte zurück, die die Ergebnisseite anzeigt.
    """
    now = clock.now().isoformat()
    area = get_area_by_id(connection, area_id)
    is_success = outcome.category in SUCCESS_CATEGORIES

    new_stability = apply_stability_delta(area["base_stability"], outcome.stability_delta)
    if outcome.pressure_absolute is not None:
        new_pressure = outcome.pressure_absolute
    else:
        new_pressure = apply_pressure_delta(area["active_pressure"], outcome.pressure_delta)

    new_main_status, secured_at = next_main_status(
        connection,
        area=area,
        area_id=area_id,
        unit_type=unit_type,
        category=outcome.category,
        new_pressure=new_pressure,
        now=now,
    )
    update_area_progress(
        connection,
        area_id=area_id,
        base_stability=new_stability,
        active_pressure=new_pressure,
        last_success_at=now if is_success else None,
        main_status=new_main_status,
        secured_at=secured_at,
    )

    room_completed_now = room_id is not None and is_success
    if room_completed_now:
        mark_room_completed(connection, room_id)

    finish_session(
        connection,
        session_id=session_id,
        result_category=outcome.category,
        score_correct=score_correct,
        score_total=score_total,
        stability_delta=new_stability - area["base_stability"],
        pressure_delta=new_pressure - area["active_pressure"],
        now=now,
    )
    connection.commit()

    return {
        "category": outcome.category,
        "stability_before": area["base_stability"],
        "stability_after": new_stability,
        "pressure_before": area["active_pressure"],
        "pressure_after": new_pressure,
        "room_completed": room_completed_now,
        "main_status_before": area["main_status"],
        "main_status_after": new_main_status,
        "boss_name": area["boss_name"],
    }
