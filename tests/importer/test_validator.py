"""Tests für importer/validator.py: Pflichtfelder und Poolgrößen-Warnungen."""

from wissensmark.importer.blocks import CardBlock, QuestionBlock
from wissensmark.importer.validator import (
    validate_area_boss_pool,
    validate_card,
    validate_question,
    validate_room_mc_pool,
)


def _question(**overrides) -> QuestionBlock:
    """Baut einen vollständigen QuestionBlock, überschreibbar für einzelne Tests."""
    fields = dict(
        qtype="multiple_choice",
        id="q1",
        status="active",
        difficulty=1,
        question="Frage?",
        options={"A": "a", "B": "b"},
        answer="A",
        unit=None,
        tolerance=None,
        tags=None,
        hint=None,
        explanation=None,
    )
    fields.update(overrides)
    return QuestionBlock(**fields)


def test_valid_multiple_choice_question_has_no_warnings():
    """Eine vollständige MC-Frage erzeugt keine Validierungsbefunde."""
    assert validate_question(_question(), "1/1/question:1") == []


def test_missing_answer_is_reported_as_error():
    """Fehlendes Pflichtfeld 'answer' wird als Fehler gemeldet."""
    warnings = validate_question(_question(answer=None), "1/1/question:1")
    assert any("answer" in w.message and w.level == "error" for w in warnings)


def test_missing_options_on_multiple_choice_is_reported():
    """Fehlende 'options' bei multiple_choice wird als Fehler gemeldet."""
    warnings = validate_question(_question(options=None), "1/1/question:1")
    assert any("options" in w.message for w in warnings)


def test_calculation_question_does_not_require_options():
    """Eine Rechenaufgabe braucht keine options, nur type/question/answer."""
    calc = _question(qtype="calculation", options=None, answer="25")
    assert validate_question(calc, "1/1/question:1") == []


def test_unknown_question_type_is_reported():
    """Ein unbekannter oder fehlender Fragetyp wird als Fehler gemeldet."""
    warnings = validate_question(_question(qtype=None), "1/1/question:1")
    assert len(warnings) == 1
    assert warnings[0].level == "error"


def test_valid_card_has_no_warnings():
    """Eine vollständige Karte erzeugt keine Validierungsbefunde."""
    card = CardBlock(id="c1", status="active", front="F", back="B")
    assert validate_card(card, "1/1/card:1") == []


def test_card_missing_back_is_reported():
    """Fehlendes Pflichtfeld 'back' bei einer Karte wird gemeldet."""
    card = CardBlock(id="c1", status="active", front="F", back=None)
    warnings = validate_card(card, "1/1/card:1")
    assert any("back" in w.message for w in warnings)


def test_room_mc_pool_below_minimum_warns_encounter_unavailable():
    """Unter ROOM_MC_MIN aktiven MC-Fragen warnt der Validator, dass der Encounter fehlt."""
    warning = validate_room_mc_pool(2, "Testraum", "1/1")
    assert warning is not None
    assert "Encounter nicht verfügbar" in warning.message


def test_room_mc_pool_at_recommended_has_no_warning():
    """Ab ROOM_MC_RECOMMENDED aktiven MC-Fragen gibt es keine Poolgrößen-Warnung mehr."""
    assert validate_room_mc_pool(5, "Testraum", "1/1") is None


def test_area_boss_pool_below_minimum_warns_boss_locked():
    """Unter AREA_BOSS_POOL_MIN aktiven Fragen warnt der Validator, dass der Boss gesperrt bleibt."""
    warning = validate_area_boss_pool(4, "Testgebiet", "1")
    assert warning is not None
    assert "Boss nicht freischaltbar" in warning.message


def test_area_boss_pool_at_recommended_has_no_warning():
    """Ab AREA_BOSS_POOL_RECOMMENDED aktiven Fragen gibt es keine Poolgrößen-Warnung mehr."""
    assert validate_area_boss_pool(15, "Testgebiet", "1") is None


def test_pool_warnings_point_to_the_generation_prompt_template():
    """P9: Poolgrößen-Warnungen nennen die Prompt-Vorlage zur Fragengenerierung als nächsten Schritt."""
    assert "docs/prompts/fragengenerierung.md" in validate_room_mc_pool(2, "Testraum", "1/1").message
    assert "docs/prompts/fragengenerierung.md" in validate_area_boss_pool(4, "Testgebiet", "1").message


def test_room_with_enough_drafts_gets_review_hint_instead_of_generation_warning():
    """Reichen die Entwürfe für einen Encounter, ist Freigabe der nächste Schritt, nicht Generieren."""
    result = validate_room_mc_pool(0, "Testraum", "1/1", draft_mc_count=5)
    assert result.level == "info"
    assert "/review" in result.message
    assert "fragengenerierung" not in result.message


def test_room_with_too_few_drafts_still_warns_about_generation():
    """Reichen aktive und Entwurfs-Fragen zusammen nicht, bleibt es bei der Generierungs-Warnung."""
    result = validate_room_mc_pool(0, "Testraum", "1/1", draft_mc_count=2)
    assert result.level == "warning"
    assert "fragengenerierung" in result.message


def test_area_with_enough_drafts_gets_review_hint():
    """Auch die Boss-Pool-Warnung verweist bei genügend Entwürfen auf die Freigabe statt auf Generierung."""
    result = validate_area_boss_pool(0, "Testgebiet", "1", draft_pool_count=12)
    assert result.level == "info"
    assert "/review" in result.message
