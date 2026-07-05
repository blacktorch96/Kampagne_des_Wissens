"""Empfehlungslogik: nächste Aktion (07_lerneinheiten.md) und Rückkehrer-Quest-Erkennung."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class Recommendation:
    """Empfohlene nächste Aktion plus Begründung für die Startseite."""

    unit_type: str
    reason: str


def recommend_next_action(
    *,
    active_pressure: int,
    decay_pressure: int,
    completed_rooms: int,
    effective_stability: int,
    boss_unlocked: bool,
    area_secured: bool,
) -> Recommendation:
    """Wendet die Entscheidungslogik in der im Konzept vorgegebenen Reihenfolge an."""
    display = max(active_pressure, decay_pressure)

    if display >= 3:
        return Recommendation("fehlerpfad", "Gegnerdruck ist 3/3. Fehlerpfad oder Kartenrast senkt den Druck.")
    if display == 2:
        return Recommendation("fehlerpfad", "Gegnerdruck ist 2/3. Eine erfolgreiche Runde kann den Druck senken.")
    if decay_pressure > 0:
        return Recommendation("kartenrast", "Zeitdruck liegt über dem Gebiet. Eine Wiederholung vertreibt den Nebel.")
    if completed_rooms < 3:
        return Recommendation("encounter", "Noch nicht alle Räume sind abgeschlossen.")
    if effective_stability < 3:
        return Recommendation("encounter", "Die Stabilität liegt unter 3/5.")
    if boss_unlocked:
        return Recommendation("bosskampf", "Der Boss ist freigeschaltet.")
    if area_secured:
        return Recommendation("naechstes_gebiet", "Das Gebiet ist gesichert. Zeit für Neues oder eine Wiederholung.")
    return Recommendation("encounter", "Weiter im aktuellen Gebiet üben.")


def find_current_area(areas: list) -> dict | None:
    """Wählt das 'aktuelle Ziel' der Startseite: das erste freigeschaltete, noch nicht gesicherte Gebiet.

    areas muss bereits in Anzeige-Reihenfolge vorliegen (Region, dann
    order_index) und je Gebiet 'unlocked'/'is_secured' enthalten.
    """
    for area in areas:
        if area["unlocked"] and not area["is_secured"]:
            return area
    return None


def find_returning_quest_area(areas: list) -> dict | None:
    """Wählt das Gebiet für die Rückkehrer-Quest: höchste base_stability unter den verfallenen Gebieten.

    Ein Gebiet gilt als verfallen, wenn sein decay_pressure == 3 ist. areas
    enthält bereits berechnete decay_pressure/base_stability-Werte je Gebiet.
    """
    decayed = [a for a in areas if a["decay_pressure"] == 3]
    if not decayed:
        return None
    return max(decayed, key=lambda a: a["base_stability"])
