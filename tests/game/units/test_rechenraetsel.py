"""Tests für game/units/rechenraetsel.py: Ergebnisregel (07_lerneinheiten.md)."""

from wissensmark.game.units.rechenraetsel import evaluate_rechenraetsel


def test_rechenraetsel_100_percent_is_triumph():
    """100% korrekt ergibt Triumph mit Stabilität +1 und keiner Druckänderung."""
    outcome = evaluate_rechenraetsel(3, 3)
    assert outcome.category == "triumph"
    assert outcome.stability_delta == 1
    assert outcome.pressure_delta == 0


def test_rechenraetsel_70_percent_boundary_is_erfolg():
    """Exakt 70% korrekt zählt noch als Erfolg (ab 70%), nicht als Rückschlag."""
    outcome = evaluate_rechenraetsel(7, 10)
    assert outcome.category == "erfolg"
    assert outcome.stability_delta == 0
    assert outcome.pressure_delta == 0


def test_rechenraetsel_below_70_percent_is_rueckschlag():
    """69% korrekt liegt unter der 70%-Schwelle und zählt als Rückschlag."""
    outcome = evaluate_rechenraetsel(69, 100)
    assert outcome.category == "rueckschlag"
    assert outcome.pressure_delta == 1


def test_rechenraetsel_single_task_correct_is_triumph():
    """Bei nur 1 Aufgabe (Minimum) zählt eine richtige Antwort als 100% -> Triumph."""
    assert evaluate_rechenraetsel(1, 1).category == "triumph"


def test_rechenraetsel_single_task_wrong_is_rueckschlag():
    """Bei nur 1 Aufgabe zählt eine falsche Antwort als 0% -> Rückschlag."""
    assert evaluate_rechenraetsel(0, 1).category == "rueckschlag"
