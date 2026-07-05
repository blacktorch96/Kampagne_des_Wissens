"""Bosskampf: Fragenmix mit Fallbacks und prozentuale Bewertung.

Die Mix-Zusammensetzung (bis zu 3 Fehlerfragen, bis zu 2 Rechenaufgaben, Rest
Multiple Choice) folgt rules_config.py (BOSS_ERROR_SHARE_MAX/BOSS_CALC_SHARE_MAX).
07_lerneinheiten.md beschreibt stattdessen eine ältere 70/20/10-Prozentaufteilung
mit Karteikarten-Anteil; der Umsetzungsplan ist bei Widersprüchen verbindlich
und enthält keinen Karten-Anteil im Bosskampf (siehe lessons.md).
"""

from __future__ import annotations

from wissensmark.game.rules_config import BOSS_CALC_SHARE_MAX, BOSS_ERROR_SHARE_MAX, BOSS_QUESTION_COUNT
from wissensmark.game.units.base import UnitOutcome


def build_boss_mix(error_questions: list, calculation_questions: list, multiple_choice_questions: list) -> list:
    """Baut den Fragenmix: bis zu 3 Fehlerfragen, bis zu 2 Rechenaufgaben, Rest MC.

    Alle drei Listen sind bereits nach Priorität sortiert und dedupliziert
    (Auswahl übernimmt selection.py). Reichen MC-Fragen nicht aus, um auf
    BOSS_QUESTION_COUNT aufzufüllen, bleibt der Mix entsprechend kürzer.
    """
    error_share = error_questions[:BOSS_ERROR_SHARE_MAX]
    calc_share = calculation_questions[:BOSS_CALC_SHARE_MAX]
    used_ids = {q["id"] for q in error_share} | {q["id"] for q in calc_share}

    remaining = BOSS_QUESTION_COUNT - len(error_share) - len(calc_share)
    mc_pool = [q for q in multiple_choice_questions if q["id"] not in used_ids]
    mc_share = mc_pool[:remaining]

    return error_share + calc_share + mc_share


def evaluate_bosskampf(correct: int, total: int) -> UnitOutcome:
    """Bewertet den Bosskampf prozentual: ab 80% Triumph, 60-79% Rückschlag, sonst Zurückgedrängt."""
    ratio = correct / total if total else 0.0
    if ratio >= 0.8:
        return UnitOutcome("triumph")
    if ratio >= 0.6:
        return UnitOutcome("rueckschlag", pressure_delta=1)
    return UnitOutcome("zurueckgedraengt", pressure_absolute=3)
