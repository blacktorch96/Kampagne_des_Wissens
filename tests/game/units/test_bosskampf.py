"""Tests für game/units/bosskampf.py: Mix-Logik (3 Szenarien) und Ergebnisregel."""

from wissensmark.game.units.bosskampf import build_boss_mix, evaluate_bosskampf


def _questions(prefix: str, count: int) -> list:
    """Baut eine Liste einfacher Fragen-Mappings mit fortlaufender ID für Mix-Tests."""
    return [{"id": f"{prefix}-{i}"} for i in range(count)]


def test_boss_mix_no_errors_fills_rest_with_mc():
    """Szenario 'keine Fehler': 0 Fehlerfragen, bis zu 2 Rechenaufgaben, Rest MC bis 10."""
    mix = build_boss_mix(
        error_questions=[],
        calculation_questions=_questions("calc", 5),
        multiple_choice_questions=_questions("mc", 20),
    )
    assert len(mix) == 10
    assert sum(1 for q in mix if q["id"].startswith("calc")) == 2
    assert sum(1 for q in mix if q["id"].startswith("mc")) == 8
    assert all(not q["id"].startswith("err") for q in mix)


def test_boss_mix_one_error_question():
    """Szenario '1 Fehler': genau 1 Fehlerfrage, bis zu 2 Rechenaufgaben, Rest MC bis 10."""
    mix = build_boss_mix(
        error_questions=_questions("err", 1),
        calculation_questions=_questions("calc", 5),
        multiple_choice_questions=_questions("mc", 20),
    )
    assert len(mix) == 10
    assert sum(1 for q in mix if q["id"].startswith("err")) == 1
    assert sum(1 for q in mix if q["id"].startswith("calc")) == 2
    assert sum(1 for q in mix if q["id"].startswith("mc")) == 7


def test_boss_mix_no_calculation_questions():
    """Szenario 'keine Rechenaufgaben': 0 Rechenaufgaben, bis zu 3 Fehlerfragen, Rest MC bis 10."""
    mix = build_boss_mix(
        error_questions=_questions("err", 5),
        calculation_questions=[],
        multiple_choice_questions=_questions("mc", 20),
    )
    assert len(mix) == 10
    assert sum(1 for q in mix if q["id"].startswith("err")) == 3
    assert sum(1 for q in mix if q["id"].startswith("calc")) == 0
    assert sum(1 for q in mix if q["id"].startswith("mc")) == 7


def test_boss_mix_shrinks_when_mc_pool_insufficient():
    """Reicht auch der MC-Pool nicht aus, bleibt der Mix kürzer als 10 (Auffüllen wenn Quellen fehlen)."""
    mix = build_boss_mix(
        error_questions=_questions("err", 3),
        calculation_questions=_questions("calc", 2),
        multiple_choice_questions=_questions("mc", 1),
    )
    assert len(mix) == 6


def test_boss_mix_never_duplicates_a_question_across_shares():
    """Eine Frage, die zufällig in mehreren Pools vorkäme, wird im MC-Anteil nicht doppelt gezählt."""
    shared = {"id": "shared-1"}
    mix = build_boss_mix(
        error_questions=[shared],
        calculation_questions=[],
        multiple_choice_questions=[shared, {"id": "mc-2"}],
    )
    ids = [q["id"] for q in mix]
    assert ids.count("shared-1") == 1


def test_bosskampf_triumph_at_80_percent():
    """Ab 80% korrekt gilt der Bosskampf als Triumph (Gebiet wird gesichert)."""
    outcome = evaluate_bosskampf(8, 10)
    assert outcome.category == "triumph"


def test_bosskampf_rueckschlag_between_60_and_79_percent():
    """60 bis 79% korrekt: Boss verwundet, aktiver Gegnerdruck +1."""
    outcome = evaluate_bosskampf(6, 10)
    assert outcome.category == "rueckschlag"
    assert outcome.pressure_delta == 1


def test_bosskampf_zurueckgedraengt_below_60_percent_sets_pressure_to_three():
    """Unter 60% korrekt: Boss drängt zurück, Gegnerdruck wird absolut auf 3/3 gesetzt."""
    outcome = evaluate_bosskampf(5, 10)
    assert outcome.category == "zurueckgedraengt"
    assert outcome.pressure_absolute == 3
