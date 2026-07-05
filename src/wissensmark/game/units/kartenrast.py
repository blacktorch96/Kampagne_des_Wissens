"""Kartenrast: 5 Karteikarten mit Selbstbewertung (07_lerneinheiten.md, Ergebnisregel)."""

from __future__ import annotations

from wissensmark.game.units.base import UnitOutcome

SELF_RATING_VALUES = {"gewusst": 1.0, "unsicher": 0.5, "nicht_gewusst": 0.0}


def score_self_ratings(self_ratings: list[str]) -> float:
    """Summiert Selbstbewertungen zu einem Gesamtwert (gewusst=1, unsicher=0,5, nicht_gewusst=0)."""
    return sum(SELF_RATING_VALUES[rating] for rating in self_ratings)


def evaluate_kartenrast(score: float) -> UnitOutcome:
    """Bewertet eine Kartenrast anhand des Gesamtwerts (max. 5 Punkte bei 5 Karten)."""
    if score >= 4:
        return UnitOutcome("triumph", stability_delta=1, pressure_delta=-1)
    if score >= 3:
        return UnitOutcome("erfolg")
    return UnitOutcome("rueckschlag", pressure_delta=1)
