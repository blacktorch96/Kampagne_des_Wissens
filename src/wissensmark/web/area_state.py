"""Baut den Anzeige-Zustand eines Gebiets aus DB-Zeilen und Engine-Berechnungen.

Bindeglied zwischen Persistenz und Templates: liest nur bereits abgerufene
Zeilen, die eigentliche Rechenlogik (Stabilität, Druck, Freischaltung) kommt
ausschließlich aus game/*. Kein eigenes SQL hier.
"""

from __future__ import annotations

import sqlite3
from datetime import datetime

from wissensmark.clock import Clock
from wissensmark.game.pressure import decay_pressure, display_pressure, is_unstable
from wissensmark.game.stability import effective_stability
from wissensmark.game.unlocking import boss_unlocked

SECURED_STATUSES = {"gesichert", "befestigt", "gemeistert"}


def is_area_secured(main_status: str) -> bool:
    """Ein Gebiet gilt als gesichert im Sinne der Freischaltlogik ab Status gesichert/befestigt/gemeistert."""
    return main_status in SECURED_STATUSES


def build_area_state(area_row: sqlite3.Row, clock: Clock, completed_rooms: int, active_pool: int) -> dict:
    """Berechnet den vollständigen Anzeige-Zustand eines Gebiets (Stabilität, Druck, Boss-Status)."""
    last_success_at = _parse_datetime(area_row["last_success_at"])
    decay = decay_pressure(clock.now(), last_success_at)
    eff_stability = effective_stability(area_row["base_stability"], decay)
    display = display_pressure(area_row["active_pressure"], decay)

    return {
        "id": area_row["id"],
        "title": area_row["title"],
        "game_name": area_row["game_name"] or area_row["title"],
        "boss_name": area_row["boss_name"],
        "main_status": area_row["main_status"],
        "base_stability": area_row["base_stability"],
        "effective_stability": eff_stability,
        "active_pressure": area_row["active_pressure"],
        "decay_pressure": decay,
        "display_pressure": display,
        "is_unstable": is_unstable(area_row["active_pressure"], decay),
        "is_secured": is_area_secured(area_row["main_status"]),
        "boss_unlocked": boss_unlocked(completed_rooms, eff_stability, area_row["active_pressure"], active_pool),
    }


def _parse_datetime(value: str | None) -> datetime | None:
    """Parst ein ISO-Datetime aus der DB; None bleibt None."""
    return datetime.fromisoformat(value) if value else None
