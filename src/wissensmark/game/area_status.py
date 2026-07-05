"""Hauptstatus-Übergänge: entdeckt -> betreten -> gesichert -> befestigt -> gemeistert.

befestigt/gemeistert sind laut 01_spielmechaniken.md als "Vorschlag" markiert,
nicht als endgültig beschlossene MVP-Regel wie das Sichern selbst. Umgesetzt
nach genau diesem Vorschlag, da der Umsetzungsplan keine abweichende Regel
nennt und für P3 ausdrücklich Tests zu diesen Übergängen verlangt.
"""

from __future__ import annotations

from datetime import datetime

MAIN_STATUSES = ("verschlossen", "entdeckt", "betreten", "gesichert", "befestigt", "gemeistert")


def enter_area() -> str:
    """Status nach der ersten Lernaktion in einem entdeckten Gebiet."""
    return "betreten"


def secure_area() -> str:
    """Status direkt nach bestandenem Boss (mindestens 80 %)."""
    return "gesichert"


def fortify_area_if_eligible(secured_at: datetime, success_at: datetime) -> str | None:
    """'befestigt', wenn mindestens 1 Tag nach dem Sichern eine Wiederholung erfolgreich war."""
    if success_at <= secured_at:
        return None
    if (success_at.date() - secured_at.date()).days >= 1:
        return "befestigt"
    return None


def master_area_if_eligible(later_successful_repeats: int, active_pressure: int) -> str | None:
    """'gemeistert', wenn mindestens 2 spätere Wiederholungen erfolgreich waren und Druck 0 ist."""
    if later_successful_repeats >= 2 and active_pressure == 0:
        return "gemeistert"
    return None
