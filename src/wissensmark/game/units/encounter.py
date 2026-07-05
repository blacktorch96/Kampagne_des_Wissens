"""Encounter: 3 Multiple-Choice-Fragen (07_lerneinheiten.md, Ergebnisregel bei 3 Fragen)."""

from __future__ import annotations

from wissensmark.game.rules_config import ENCOUNTER_QUESTIONS
from wissensmark.game.units.base import UnitOutcome


def evaluate_encounter(correct_count: int) -> UnitOutcome:
    """Bewertet einen Encounter mit ENCOUNTER_QUESTIONS (3) Fragen."""
    if correct_count == ENCOUNTER_QUESTIONS:
        return UnitOutcome("triumph", stability_delta=1, pressure_delta=-1)
    if correct_count == 2:
        return UnitOutcome("erfolg")
    if correct_count == 1:
        return UnitOutcome("rueckschlag", pressure_delta=1)
    return UnitOutcome("zurueckgedraengt", pressure_delta=2)
