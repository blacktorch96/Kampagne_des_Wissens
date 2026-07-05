"""Gebietsansicht: Räume, Werte und verfügbare Aktionen je Raum (04_ui_und_optik.md)."""

from __future__ import annotations

import sqlite3

from flask import Blueprint, abort, current_app, render_template

from wissensmark.db.connection import get_connection
from wissensmark.db.repo_cards import get_cards_by_room
from wissensmark.db.repo_questions import count_active_questions_for_area, get_questions_by_room
from wissensmark.db.repo_rooms import count_completed_rooms_for_area, get_rooms_by_area
from wissensmark.game.rules_config import ROOM_MC_MIN
from wissensmark.web.area_state import build_area_state

bp = Blueprint("area", __name__)


@bp.route("/gebiet/<int:area_id>")
def area_detail(area_id: int):
    """Zeigt ein Gebiet mit seinen Räumen, Stabilitäts-/Druckwerten und verfügbaren Aktionen."""
    connection = get_connection(current_app.config["DB_PATH"])
    clock = current_app.config["CLOCK"]

    area = _fetch_area(connection, area_id)
    if area is None:
        abort(404)

    completed_rooms = count_completed_rooms_for_area(connection, area_id)
    active_pool = count_active_questions_for_area(connection, area_id)
    state = build_area_state(area, clock, completed_rooms, active_pool)
    room_views = [_build_room_view(connection, room) for room in get_rooms_by_area(connection, area_id)]

    connection.close()
    return render_template("area.html", area=state, rooms=room_views)


def _fetch_area(connection: sqlite3.Connection, area_id: int) -> sqlite3.Row | None:
    """Liefert ein einzelnes, nicht archiviertes Gebiet über seine ID, oder None."""
    cursor = connection.execute("SELECT * FROM areas WHERE id = ? AND is_archived = 0", (area_id,))
    return cursor.fetchone()


def _build_room_view(connection: sqlite3.Connection, room: sqlite3.Row) -> dict:
    """Bestimmt Titel, Status und verfügbare Aktionen für einen Raum."""
    questions = get_questions_by_room(connection, room["id"])
    cards = get_cards_by_room(connection, room["id"])
    active_mc = sum(1 for q in questions if q["status"] == "active" and q["qtype"] == "multiple_choice")
    active_calc = sum(1 for q in questions if q["status"] == "active" and q["qtype"] == "calculation")

    return {
        "id": room["id"],
        "title": room["title"],
        "game_name": room["game_name"] or room["title"],
        "encounter_name": room["encounter_name"],
        "is_completed": bool(room["is_completed"]),
        "encounter_available": active_mc >= ROOM_MC_MIN,
        "rechenraetsel_available": active_calc > 0,
        "kartenrast_available": len(cards) > 0,
    }
