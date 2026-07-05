"""Rechenrätsel: 1 bis 3 Rechenaufgaben (07_lerneinheiten.md, Ergebnisregel)."""

from __future__ import annotations

from wissensmark.game.units.base import UnitOutcome


def evaluate_rechenraetsel(correct: int, total: int) -> UnitOutcome:
    """Bewertet ein Rechenrätsel prozentual: 100% Triumph, ab 70% Erfolg, sonst Rückschlag."""
    ratio = correct / total if total else 0.0
    if ratio >= 1.0:
        return UnitOutcome("triumph", stability_delta=1)
    if ratio >= 0.7:
        return UnitOutcome("erfolg")
    return UnitOutcome("rueckschlag", pressure_delta=1)
