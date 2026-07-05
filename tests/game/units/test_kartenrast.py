"""Tests für game/units/kartenrast.py: Selbstbewertung und Ergebnisregel (07_lerneinheiten.md)."""

import pytest

from wissensmark.game.units.kartenrast import evaluate_kartenrast, score_self_ratings


def test_score_self_ratings_matches_concept_example():
    """3 gewusst, 1 unsicher, 1 nicht gewusst ergibt 3,5 von 5 (Beispiel aus 07_lerneinheiten.md)."""
    ratings = ["gewusst", "gewusst", "gewusst", "unsicher", "nicht_gewusst"]
    assert score_self_ratings(ratings) == 3.5


@pytest.mark.parametrize(
    ("score", "category", "stability_delta", "pressure_delta"),
    [
        (5.0, "triumph", 1, -1),
        (4.0, "triumph", 1, -1),
        (3.5, "erfolg", 0, 0),
        (3.0, "erfolg", 0, 0),
        (2.5, "rueckschlag", 0, 1),
        (0.0, "rueckschlag", 0, 1),
    ],
)
def test_kartenrast_result_categories(score, category, stability_delta, pressure_delta):
    """Punktebereiche 4-5 / 3-3,5 / unter 3 ergeben exakt die dokumentierten Kategorien."""
    outcome = evaluate_kartenrast(score)
    assert outcome.category == category
    assert outcome.stability_delta == stability_delta
    assert outcome.pressure_delta == pressure_delta
