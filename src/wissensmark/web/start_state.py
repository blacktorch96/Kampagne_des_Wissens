"""Baut den Anzeige-Zustand der Startseite: aktuelles Ziel, Empfehlung, Weltstatus, Rückkehrer-Quest.

Reine Aggregation über bereits berechnete Gebiets-Zustände (aus
area_state.py::build_area_state) - keine eigenen DB-Zugriffe, die
Entscheidungslogik selbst kommt ausschließlich aus game/recommender.py.
"""

from __future__ import annotations

from wissensmark.game.recommender import find_current_area, find_returning_quest_area, recommend_next_action


def build_start_state(all_areas: list[dict]) -> dict:
    """Aggregiert die Gebiets-Zustände aller Regionen zur Startseiten-Ansicht."""
    unlocked_areas = [area for area in all_areas if area["unlocked"]]

    current_area = find_current_area(unlocked_areas)
    returning_quest_area = find_returning_quest_area(unlocked_areas)

    recommendation = None
    if current_area is not None:
        recommendation = recommend_next_action(
            active_pressure=current_area["active_pressure"],
            decay_pressure=current_area["decay_pressure"],
            completed_rooms=current_area["completed_rooms"],
            effective_stability=current_area["effective_stability"],
            boss_unlocked=current_area["boss_unlocked"],
            area_secured=current_area["is_secured"],
        )

    world_status = {
        "gesichert": sum(1 for area in unlocked_areas if area["is_secured"]),
        "instabil": sum(1 for area in unlocked_areas if area["is_unstable"]),
        "verschlossen": len(all_areas) - len(unlocked_areas),
    }

    return {
        "current_area": current_area,
        "recommendation": recommendation,
        "returning_quest_area": returning_quest_area,
        "world_status": world_status,
    }
