"""Fehlerpfad: 3 frühere Fehler erneut lösen (07_lerneinheiten.md, Ergebnisregel)."""

from __future__ import annotations

from wissensmark.game.rules_config import FEHLERPFAD_QUESTIONS
from wissensmark.game.units.base import UnitOutcome


def evaluate_fehlerpfad(correct_count: int) -> UnitOutcome:
    """Bewertet einen Fehlerpfad mit FEHLERPFAD_QUESTIONS (3) früheren Fehlern."""
    if correct_count == FEHLERPFAD_QUESTIONS:
        return UnitOutcome("triumph", stability_delta=1, pressure_delta=-1)
    if correct_count == 2:
        return UnitOutcome("erfolg", pressure_delta=-1)
    if correct_count == 1:
        return UnitOutcome("rueckschlag")
    return UnitOutcome("zurueckgedraengt")
