"""Startet eine neue Lerneinheit: wählt Inhalte aus, legt die Session an, leitet zum ersten Schritt weiter."""

from __future__ import annotations

from flask import abort, current_app, redirect, url_for

from wissensmark.db.connection import get_connection
from wissensmark.db.repo_areas import get_area_by_id
from wissensmark.db.repo_progress import create_session
from wissensmark.db.repo_questions import count_active_questions_for_area
from wissensmark.db.repo_rooms import count_completed_rooms_for_area, count_rooms_for_area, get_room_by_id
from wissensmark.web.area_state import build_area_state
from wissensmark.web.unit_blueprint import bp
from wissensmark.web.unit_selection import (
    select_for_bosskampf,
    select_for_encounter,
    select_for_fehlerpfad,
    select_for_kartenrast,
    select_for_rechenraetsel,
)
from wissensmark.web.unit_session import start_run

_ROOM_SELECTORS = {
    "encounter": select_for_encounter,
    "rechenraetsel": select_for_rechenraetsel,
}


@bp.route("/raum/<int:room_id>/<string:unit_type>/start")
def start_room_unit(room_id: int, unit_type: str):
    """Startet Encounter, Kartenrast oder Rechenrätsel für einen Raum."""
    connection = get_connection(current_app.config["DB_PATH"])
    room = get_room_by_id(connection, room_id)
    if room is None:
        connection.close()
        abort(404)

    if unit_type == "kartenrast":
        items = select_for_kartenrast(connection, room_id, room["area_id"])
    elif unit_type in _ROOM_SELECTORS:
        items = _ROOM_SELECTORS[unit_type](connection, room_id)
    else:
        connection.close()
        abort(404)

    if not items:
        connection.close()
        return redirect(url_for("area.area_detail", area_id=room["area_id"]))

    now = current_app.config["CLOCK"].now().isoformat()
    session_id = create_session(connection, unit_type=unit_type, area_id=room["area_id"], room_id=room_id, now=now)
    connection.commit()
    connection.close()

    start_run(
        session_id=session_id,
        unit_type=unit_type,
        area_id=room["area_id"],
        room_id=room_id,
        item_ids=[item["id"] for item in items],
    )
    return redirect(url_for("unit.step"))


@bp.route("/gebiet/<int:area_id>/fehlerpfad/start")
def start_fehlerpfad(area_id: int):
    """Startet den Fehlerpfad für ein Gebiet (nicht raumgebunden, gebietsweite Fehlerhistorie)."""
    connection = get_connection(current_app.config["DB_PATH"])
    area = get_area_by_id(connection, area_id)
    if area is None:
        connection.close()
        abort(404)

    items = select_for_fehlerpfad(connection, area_id)
    if not items:
        connection.close()
        return redirect(url_for("area.area_detail", area_id=area_id))

    now = current_app.config["CLOCK"].now().isoformat()
    session_id = create_session(connection, unit_type="fehlerpfad", area_id=area_id, room_id=None, now=now)
    connection.commit()
    connection.close()

    start_run(
        session_id=session_id,
        unit_type="fehlerpfad",
        area_id=area_id,
        room_id=None,
        item_ids=[item["id"] for item in items],
    )
    return redirect(url_for("unit.step"))


@bp.route("/gebiet/<int:area_id>/boss/start")
def start_boss(area_id: int):
    """Startet den Bosskampf für ein Gebiet, sofern der Boss freigeschaltet ist."""
    connection = get_connection(current_app.config["DB_PATH"])
    clock = current_app.config["CLOCK"]
    area = get_area_by_id(connection, area_id)
    if area is None:
        connection.close()
        abort(404)

    completed_rooms = count_completed_rooms_for_area(connection, area_id)
    total_rooms = count_rooms_for_area(connection, area_id)
    active_pool = count_active_questions_for_area(connection, area_id)
    state = build_area_state(area, clock, completed_rooms, total_rooms, active_pool)
    if not state["boss_unlocked"]:
        connection.close()
        return redirect(url_for("area.area_detail", area_id=area_id))

    items = select_for_bosskampf(connection, area_id)
    if not items:
        connection.close()
        return redirect(url_for("area.area_detail", area_id=area_id))

    now = clock.now().isoformat()
    session_id = create_session(connection, unit_type="bosskampf", area_id=area_id, room_id=None, now=now)
    connection.commit()
    connection.close()

    start_run(
        session_id=session_id,
        unit_type="bosskampf",
        area_id=area_id,
        room_id=None,
        item_ids=[item["id"] for item in items],
    )
    return redirect(url_for("unit.step"))
