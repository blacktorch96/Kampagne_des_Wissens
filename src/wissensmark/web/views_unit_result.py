"""Schließt eine Lerneinheit ab: berechnet und übernimmt das Ergebnis, zeigt die Ergebnisseite."""

from __future__ import annotations

import sqlite3

from flask import current_app, redirect, render_template, url_for

from wissensmark.db.connection import get_connection
from wissensmark.db.repo_areas import get_area_by_id
from wissensmark.db.repo_questions import count_active_questions_for_area
from wissensmark.db.repo_rooms import count_completed_rooms_for_area, count_rooms_for_area
from wissensmark.game.recommender import recommend_next_action
from wissensmark.web.area_state import build_area_state
from wissensmark.web.unit_apply import apply_unit_outcome
from wissensmark.web.unit_blueprint import bp
from wissensmark.web.unit_evaluate import evaluate_run
from wissensmark.web.unit_session import clear_run, get_active_run


@bp.route("/einheit/ergebnis")
def finish():
    """Berechnet das Ergebnis eines abgeschlossenen Durchlaufs, wendet es an und zeigt es an."""
    run = get_active_run()
    if run is None:
        return redirect(url_for("map.world_map"))

    connection = get_connection(current_app.config["DB_PATH"])
    clock = current_app.config["CLOCK"]

    outcome, score_correct, score_total = evaluate_run(run)
    applied = apply_unit_outcome(
        connection,
        session_id=run["session_id"],
        area_id=run["area_id"],
        room_id=run["room_id"],
        unit_type=run["unit_type"],
        outcome=outcome,
        score_correct=score_correct,
        score_total=score_total,
        clock=clock,
    )
    recommendation = _build_recommendation(connection, run["area_id"], clock)
    connection.close()
    clear_run()

    result = {"unit_type": run["unit_type"], "score_correct": score_correct, "score_total": score_total, **applied}
    return render_template("unit_result.html", result=result, recommendation=recommendation)


def _build_recommendation(connection: sqlite3.Connection, area_id: int, clock):
    """Baut die Folgeempfehlung für die Ergebnisseite anhand des aktualisierten Gebietszustands."""
    area = get_area_by_id(connection, area_id)
    completed_rooms = count_completed_rooms_for_area(connection, area_id)
    total_rooms = count_rooms_for_area(connection, area_id)
    active_pool = count_active_questions_for_area(connection, area_id)
    state = build_area_state(area, clock, completed_rooms, total_rooms, active_pool)

    return recommend_next_action(
        active_pressure=state["active_pressure"],
        decay_pressure=state["decay_pressure"],
        completed_rooms=completed_rooms,
        effective_stability=state["effective_stability"],
        boss_unlocked=state["boss_unlocked"],
        area_secured=state["is_secured"],
    )
