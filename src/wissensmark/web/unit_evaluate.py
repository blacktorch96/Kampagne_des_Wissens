"""Berechnet das UnitOutcome eines abgeschlossenen Durchlaufs aus dem Session-Zwischenstand."""

from __future__ import annotations

from wissensmark.game.units.base import UnitOutcome
from wissensmark.game.units.bosskampf import evaluate_bosskampf
from wissensmark.game.units.encounter import evaluate_encounter
from wissensmark.game.units.fehlerpfad import evaluate_fehlerpfad
from wissensmark.game.units.kartenrast import evaluate_kartenrast
from wissensmark.game.units.rechenraetsel import evaluate_rechenraetsel


def evaluate_run(run: dict) -> tuple[UnitOutcome, int, int]:
    """Wertet einen abgeschlossenen Durchlauf aus: (Ergebnis, erreichte Punkte, Gesamtzahl)."""
    total = len(run["item_ids"])

    if run["unit_type"] == "kartenrast":
        score = run["score"]
        return evaluate_kartenrast(score), round(score), total
    if run["unit_type"] == "encounter":
        correct = run["correct_count"]
        return evaluate_encounter(correct), correct, total
    if run["unit_type"] == "rechenraetsel":
        correct = run["correct_count"]
        return evaluate_rechenraetsel(correct, total), correct, total
    if run["unit_type"] == "fehlerpfad":
        correct = run["correct_count"]
        return evaluate_fehlerpfad(correct), correct, total
    if run["unit_type"] == "bosskampf":
        correct = run["correct_count"]
        return evaluate_bosskampf(correct, total), correct, total

    raise ValueError(f"Unbekannter unit_type: {run['unit_type']!r}")
