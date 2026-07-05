"""Bewertung: Multiple-Choice-Vergleich und Zahlenparser für Rechenantworten.

Der Zahlenparser akzeptiert deutsches Komma und englischen Punkt als
Dezimaltrennzeichen sowie eine optionale angehängte Einheit, z. B. "25 %",
"25,0", "24,5", "25.5" (07_lerneinheiten.md, Abschnitt Rechenrätsel).
"""

from __future__ import annotations


def parse_numeric_answer(raw: str, unit: str | None = None) -> float:
    """Parst eine Nutzereingabe zu einer Zahl, tolerant gegenüber Einheit und Dezimaltrennzeichen."""
    text = raw.strip()
    if unit:
        text = text.removesuffix(unit).strip()
    text = text.replace(",", ".")
    return float(text)


def grade_calculation_answer(raw: str, expected: str, unit: str | None, tolerance: float | None) -> bool:
    """Prüft eine Rechenantwort gegen die erwartete Zahl mit optionaler Toleranz."""
    given = parse_numeric_answer(raw, unit)
    target = parse_numeric_answer(expected, unit)
    allowed_diff = tolerance if tolerance is not None else 0.0
    return abs(given - target) <= allowed_diff


def grade_multiple_choice_answer(given_letter: str, correct_letter: str) -> bool:
    """Prüft eine Multiple-Choice-Antwort (Buchstabenvergleich, groß-/kleinschreibungstolerant)."""
    return given_letter.strip().upper() == correct_letter.strip().upper()
