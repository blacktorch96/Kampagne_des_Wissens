"""Tests für game/grading.py: Zahlenparser (dt./engl. Dezimaltrennzeichen, Einheit, Toleranz)."""

import pytest

from wissensmark.game.grading import (
    grade_calculation_answer,
    grade_multiple_choice_answer,
    parse_numeric_answer,
)


@pytest.mark.parametrize(
    ("raw", "unit", "expected"),
    [
        ("25", None, 25.0),
        ("25 %", "%", 25.0),
        ("25%", "%", 25.0),
        ("25,0", None, 25.0),
        ("24,5", None, 24.5),
        ("25.5", None, 25.5),
    ],
)
def test_parse_numeric_answer_accepts_documented_formats(raw, unit, expected):
    """Alle im Konzept genannten Eingabeformen werden korrekt geparst (07_lerneinheiten.md)."""
    assert parse_numeric_answer(raw, unit) == expected


def test_grade_calculation_answer_within_tolerance_is_correct():
    """Eine Antwort innerhalb der Toleranz gilt als richtig (24,5 bei answer=25, tolerance=0.5)."""
    assert grade_calculation_answer("24,5", expected="25", unit="%", tolerance=0.5) is True


def test_grade_calculation_answer_outside_tolerance_is_wrong():
    """Eine Antwort außerhalb der Toleranz gilt als falsch."""
    assert grade_calculation_answer("24", expected="25", unit="%", tolerance=0.5) is False


def test_grade_calculation_answer_with_unit_suffix_and_comma():
    """'25,0 %' wird korrekt gegen answer=25 unit=% geprüft."""
    assert grade_calculation_answer("25,0 %", expected="25", unit="%", tolerance=0.5) is True


def test_grade_calculation_answer_without_tolerance_requires_exact_match():
    """Ohne Toleranz muss die Antwort exakt (nach Parsing) übereinstimmen."""
    assert grade_calculation_answer("25.0", expected="25", unit=None, tolerance=None) is True
    assert grade_calculation_answer("25.1", expected="25", unit=None, tolerance=None) is False


def test_grade_multiple_choice_answer_correct():
    """Ein Buchstabenvergleich, der genau übereinstimmt, gilt als richtig."""
    assert grade_multiple_choice_answer("B", "B") is True


def test_grade_multiple_choice_answer_case_insensitive():
    """Der Vergleich ist tolerant gegenüber Groß-/Kleinschreibung."""
    assert grade_multiple_choice_answer("b", "B") is True


def test_grade_multiple_choice_answer_wrong():
    """Ein abweichender Buchstabe gilt als falsch."""
    assert grade_multiple_choice_answer("A", "B") is False
