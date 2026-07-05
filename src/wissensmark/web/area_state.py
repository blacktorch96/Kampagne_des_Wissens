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
from wissensmark.game.rules_config import AREA_BOSS_POOL_MIN, BOSS_UNLOCK_EFF_STABILITY, BOSS_UNLOCK_ROOMS, PRESSURE_MAX
from wissensmark.game.stability import effective_stability
from wissensmark.game.unlocking import boss_unlocked

SECURED_STATUSES = {"gesichert", "befestigt", "gemeistert"}


def is_area_secured(main_status: str) -> bool:
    """Ein Gebiet gilt als gesichert im Sinne der Freischaltlogik ab Status gesichert/befestigt/gemeistert."""
    return main_status in SECURED_STATUSES


def boss_lock_reasons(
    completed_rooms: int, total_rooms: int, effective_stability_value: int, active_pressure: int, active_pool: int
) -> list[str]:
    """Erklärt in Klartext, welche Bedingungen für die Boss-Freischaltung noch fehlen (leer, wenn freigeschaltet)."""
    reasons = []
    if total_rooms < BOSS_UNLOCK_ROOMS:
        reasons.append(f"Gebiet hat zu wenige Räume, um einen Boss freizuschalten ({total_rooms} von mindestens {BOSS_UNLOCK_ROOMS}).")
    elif completed_rooms < total_rooms:
        reasons.append(f"Noch nicht alle Räume abgeschlossen ({completed_rooms} von {total_rooms}).")
    if effective_stability_value < BOSS_UNLOCK_EFF_STABILITY:
        reasons.append(f"Stabilität zu niedrig ({effective_stability_value}/5, benötigt mindestens {BOSS_UNLOCK_EFF_STABILITY}/5).")
    if active_pressure >= PRESSURE_MAX:
        reasons.append("Das Gebiet ist instabil (Gegnerdruck 3/3). Mindestens eine Stabilisierungsaktion ist nötig.")
    if active_pool < AREA_BOSS_POOL_MIN:
        reasons.append(f"Zu wenige aktive Fragen im Gebiet ({active_pool} von mindestens {AREA_BOSS_POOL_MIN}).")
    return reasons


def build_area_state(
    area_row: sqlite3.Row, clock: Clock, completed_rooms: int, total_rooms: int, active_pool: int
) -> dict:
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
        "boss_unlocked": boss_unlocked(completed_rooms, total_rooms, eff_stability, area_row["active_pressure"], active_pool),
        "boss_lock_reasons": boss_lock_reasons(
            completed_rooms, total_rooms, eff_stability, area_row["active_pressure"], active_pool
        ),
        "completed_rooms": completed_rooms,
        "total_rooms": total_rooms,
    }


def _parse_datetime(value: str | None) -> datetime | None:
    """Parst ein ISO-Datetime aus der DB; None bleibt None."""
    return datetime.fromisoformat(value) if value else None
