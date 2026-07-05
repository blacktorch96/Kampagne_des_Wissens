"""Tests für game/recommender.py: Entscheidungslogik und Rückkehrer-Quest-Erkennung."""

from wissensmark.game.recommender import find_returning_quest_area, recommend_next_action

BASE_STATE = dict(
    active_pressure=0,
    decay_pressure=0,
    completed_rooms=3,
    effective_stability=3,
    boss_unlocked=False,
    area_secured=False,
)


def test_recommends_fehlerpfad_at_pressure_three():
    """Bei sichtbarem Druck 3/3 wird der Fehlerpfad empfohlen (höchste Priorität)."""
    state = {**BASE_STATE, "active_pressure": 3}
    assert recommend_next_action(**state).unit_type == "fehlerpfad"


def test_recommends_fehlerpfad_at_pressure_two():
    """Bei sichtbarem Druck 2/3 wird ebenfalls der Fehlerpfad empfohlen."""
    state = {**BASE_STATE, "active_pressure": 2}
    assert recommend_next_action(**state).unit_type == "fehlerpfad"


def test_recommends_kartenrast_when_time_pressure_present():
    """Ohne Fehlerdruck, aber mit Zeitdruck wird eine Kartenrast empfohlen."""
    state = {**BASE_STATE, "decay_pressure": 1}
    assert recommend_next_action(**state).unit_type == "kartenrast"


def test_recommends_encounter_when_fewer_than_three_rooms_completed():
    """Solange weniger als 3 Räume abgeschlossen sind, wird der nächste Raum (Encounter) empfohlen."""
    state = {**BASE_STATE, "completed_rooms": 1, "effective_stability": 4}
    assert recommend_next_action(**state).unit_type == "encounter"


def test_recommends_encounter_when_stability_below_three():
    """Bei Stabilität unter 3/5 wird Encounter/Kartenrast empfohlen (hier: Encounter)."""
    state = {**BASE_STATE, "effective_stability": 2}
    assert recommend_next_action(**state).unit_type == "encounter"


def test_recommends_bosskampf_when_boss_unlocked():
    """Ist der Boss freigeschaltet und alles andere in Ordnung, wird der Bosskampf empfohlen."""
    state = {**BASE_STATE, "boss_unlocked": True}
    assert recommend_next_action(**state).unit_type == "bosskampf"


def test_recommends_next_area_when_secured():
    """Ist das Gebiet gesichert und kein Boss mehr offen, wird das nächste Gebiet empfohlen."""
    state = {**BASE_STATE, "area_secured": True}
    assert recommend_next_action(**state).unit_type == "naechstes_gebiet"


def test_pressure_priority_beats_boss_unlocked():
    """Hoher Gegnerdruck hat Vorrang vor einem freigeschalteten Boss."""
    state = {**BASE_STATE, "active_pressure": 3, "boss_unlocked": True}
    assert recommend_next_action(**state).unit_type == "fehlerpfad"


def test_returning_quest_picks_highest_stability_among_decayed_areas():
    """Unter mehreren verfallenen Gebieten (decay_pressure==3) gewinnt die höchste base_stability."""
    areas = [
        {"id": 1, "decay_pressure": 3, "base_stability": 2},
        {"id": 2, "decay_pressure": 3, "base_stability": 4},
        {"id": 3, "decay_pressure": 1, "base_stability": 5},
    ]
    result = find_returning_quest_area(areas)
    assert result["id"] == 2


def test_returning_quest_returns_none_when_nothing_decayed():
    """Ohne verfallene Gebiete gibt es keine Rückkehrer-Quest."""
    areas = [{"id": 1, "decay_pressure": 1, "base_stability": 3}]
    assert find_returning_quest_area(areas) is None
