"""Bestimmt den nächsten Gebiets-Hauptstatus nach einer Lerneinheit (sichern/befestigen/meistern).

Orchestriert nur: liest bereits abgerufene Zustände und einen einzigen
Zähl-Query, die eigentlichen Übergangsregeln kommen ausschließlich aus
game/area_status.py.
"""

from __future__ import annotations

import sqlite3
from datetime import datetime

from wissensmark.db.repo_progress import count_successful_sessions_since
from wissensmark.game.area_status import enter_area, fortify_area_if_eligible, master_area_if_eligible, secure_area
from wissensmark.game.units.base import SUCCESS_CATEGORIES

_SECURED_OR_LATER = {"gesichert", "befestigt", "gemeistert"}


def next_main_status(
    connection: sqlite3.Connection,
    *,
    area: sqlite3.Row,
    area_id: int,
    unit_type: str,
    category: str,
    new_pressure: int,
    now: str,
) -> tuple[str, str | None]:
    """Berechnet (neuer Hauptstatus, neues secured_at) nach einer abgeschlossenen Lerneinheit.

    secured_at wird nur beim frischen Sichern zurückgegeben (sonst None, der
    bestehende Wert bleibt über COALESCE in update_area_progress erhalten).
    """
    current_status = area["main_status"]
    is_success = category in SUCCESS_CATEGORIES

    if unit_type == "bosskampf" and category == "triumph":
        return secure_area(), now

    if current_status == "entdeckt":
        return enter_area(), None

    if not is_success or current_status not in _SECURED_OR_LATER:
        return current_status, None

    if current_status == "gesichert":
        secured_at = datetime.fromisoformat(area["secured_at"])
        new_status = fortify_area_if_eligible(secured_at, datetime.fromisoformat(now))
        return new_status or current_status, None

    if current_status == "befestigt":
        later_repeats = count_successful_sessions_since(connection, area_id, area["secured_at"]) + 1
        new_status = master_area_if_eligible(later_repeats, new_pressure)
        return new_status or current_status, None

    return current_status, None
