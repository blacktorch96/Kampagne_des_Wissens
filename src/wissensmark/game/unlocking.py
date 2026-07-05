"""Gebiets- und Boss-Freischaltung (Umsetzungsplan Abschnitt 5, 01_spielmechaniken.md)."""

from __future__ import annotations

from wissensmark.game.rules_config import (
    AREA_BOSS_POOL_MIN,
    BOSS_UNLOCK_EFF_STABILITY,
    BOSS_UNLOCK_ROOMS,
    FREE_AREAS,
    UNLOCK_REQUIRED_SECURED,
)


def area_unlocked(area_index: int, previous_areas_secured: list[bool]) -> bool:
    """Gebiet an Position area_index (1-basiert) freigeschaltet?

    Die ersten FREE_AREAS Gebiete einer Region sind immer frei. Danach müssen
    mindestens UNLOCK_REQUIRED_SECURED der drei direkt vorherigen Gebiete
    gesichert sein. previous_areas_secured enthält die is_secured-Flags aller
    Gebiete vor diesem, in Reihenfolge; nur die letzten drei zählen.
    """
    if area_index <= FREE_AREAS:
        return True
    previous_three = previous_areas_secured[-3:]
    return sum(previous_three) >= UNLOCK_REQUIRED_SECURED


def boss_unlocked(
    completed_rooms: int,
    total_rooms: int,
    effective_stability: int,
    active_pressure: int,
    active_auto_gradable_pool: int,
) -> bool:
    """Boss-Freischaltung: ALLE Räume abgeschlossen (mindestens BOSS_UNLOCK_ROOMS insgesamt), Stabilität >= 3/5, kein Instabilitäts-Druck, Poolgröße.

    "Alle Räume" statt nur BOSS_UNLOCK_ROOMS abgeschlossener Räume, weil sich
    beim Spieltest zeigte, dass sonst ein Gebiet mit mehr als BOSS_UNLOCK_ROOMS
    Räumen den Boss freischaltet, obwohl noch unbearbeitete Räume übrig sind.
    """
    return (
        total_rooms >= BOSS_UNLOCK_ROOMS
        and completed_rooms >= total_rooms
        and effective_stability >= BOSS_UNLOCK_EFF_STABILITY
        and active_pressure < 3
        and active_auto_gradable_pool >= AREA_BOSS_POOL_MIN
    )
