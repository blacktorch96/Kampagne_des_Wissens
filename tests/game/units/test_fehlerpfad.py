"""Tests für game/units/fehlerpfad.py: Ergebnisregel (07_lerneinheiten.md)."""

import pytest

from wissensmark.game.units.fehlerpfad import evaluate_fehlerpfad


@pytest.mark.parametrize(
    ("correct", "category", "stability_delta", "pressure_delta"),
    [
        (3, "triumph", 1, -1),
        (2, "erfolg", 0, -1),
        (1, "rueckschlag", 0, 0),
        (0, "zurueckgedraengt", 0, 0),
    ],
)
def test_fehlerpfad_result_categories(correct, category, stability_delta, pressure_delta):
    """Jede Trefferzahl 0..3 ergibt exakt die im Konzept dokumentierte Kategorie und Wirkung."""
    outcome = evaluate_fehlerpfad(correct)
    assert outcome.category == category
    assert outcome.stability_delta == stability_delta
    assert outcome.pressure_delta == pressure_delta
