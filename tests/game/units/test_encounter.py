"""Tests für game/units/encounter.py: Ergebnisregel bei 3 Fragen (07_lerneinheiten.md)."""

import pytest

from wissensmark.game.units.encounter import evaluate_encounter


@pytest.mark.parametrize(
    ("correct", "category", "stability_delta", "pressure_delta"),
    [
        (3, "triumph", 1, -1),
        (2, "erfolg", 0, 0),
        (1, "rueckschlag", 0, 1),
        (0, "zurueckgedraengt", 0, 2),
    ],
)
def test_encounter_result_categories(correct, category, stability_delta, pressure_delta):
    """Jede Trefferzahl 0..3 ergibt exakt die im Konzept dokumentierte Kategorie und Wirkung."""
    outcome = evaluate_encounter(correct)
    assert outcome.category == category
    assert outcome.stability_delta == stability_delta
    assert outcome.pressure_delta == pressure_delta
