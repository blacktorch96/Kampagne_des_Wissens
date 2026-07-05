"""Weltkarte: Übersicht aller Regionen und Gebiete mit Status (04_ui_und_optik.md)."""

from __future__ import annotations

import sqlite3

from flask import Blueprint, current_app, render_template

from wissensmark.db.connection import get_connection
from wissensmark.db.repo_areas import get_areas_by_region
from wissensmark.db.repo_questions import count_active_questions_for_area
from wissensmark.db.repo_rooms import count_completed_rooms_for_area, count_rooms_for_area
from wissensmark.game.unlocking import area_unlocked
from wissensmark.web.area_state import build_area_state
from wissensmark.web.start_state import build_start_state

bp = Blueprint("map", __name__)


@bp.route("/")
def world_map():
    """Zeigt die Startseite (aktuelles Ziel, Empfehlung, Weltstatus) plus die Weltkarte aller Regionen."""
    connection = get_connection(current_app.config["DB_PATH"])
    clock = current_app.config["CLOCK"]

    region_views = [_build_region_view(connection, region, clock) for region in _fetch_regions(connection)]

    connection.close()
    all_areas = [area for region in region_views for area in region["areas"]]
    start = build_start_state(all_areas)
    return render_template("map.html", regions=region_views, start=start)


def _fetch_regions(connection: sqlite3.Connection) -> list[sqlite3.Row]:
    """Liefert alle Regionen, sortiert nach Erstimport-Reihenfolge (ID)."""
    cursor = connection.execute("SELECT * FROM regions ORDER BY id")
    return cursor.fetchall()


def _build_region_view(connection: sqlite3.Connection, region: sqlite3.Row, clock) -> dict:
    """Baut die Gebietsliste einer Region inklusive Freischalt-Status."""
    areas = get_areas_by_region(connection, region["id"])
    area_views = []
    secured_so_far: list[bool] = []

    for area in areas:
        completed_rooms = count_completed_rooms_for_area(connection, area["id"])
        total_rooms = count_rooms_for_area(connection, area["id"])
        active_pool = count_active_questions_for_area(connection, area["id"])
        state = build_area_state(area, clock, completed_rooms, total_rooms, active_pool)
        state["unlocked"] = area_unlocked(area["order_index"], secured_so_far)
        area_views.append(state)
        secured_so_far.append(state["is_secured"])

    return {"id": region["id"], "title": region["title"], "areas": area_views}
