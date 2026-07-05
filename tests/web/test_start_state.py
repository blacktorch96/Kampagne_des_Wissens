"""Tests für web/start_state.py: reine Aggregation bereits berechneter Gebiets-Zustände zur Startseite."""

from wissensmark.web.start_state import build_start_state

_BASE_AREA = dict(
    game_name="Testgebiet",
    unlocked=True,
    is_secured=False,
    is_unstable=False,
    active_pressure=0,
    decay_pressure=0,
    completed_rooms=3,
    effective_stability=3,
    boss_unlocked=False,
)


def test_current_area_and_recommendation_for_single_unsecured_area():
    """Ein einzelnes freigeschaltetes, unfertiges Gebiet wird als aktuelles Ziel mit Empfehlung übernommen."""
    state = build_start_state([{**_BASE_AREA, "id": 1}])
    assert state["current_area"]["id"] == 1
    assert state["recommendation"].unit_type == "encounter"


def test_no_recommendation_when_no_current_area():
    """Ohne freigeschaltetes, unfertiges Gebiet gibt es kein aktuelles Ziel und keine Empfehlung."""
    state = build_start_state([{**_BASE_AREA, "id": 1, "unlocked": False}])
    assert state["current_area"] is None
    assert state["recommendation"] is None


def test_world_status_counts_locked_secured_and_unstable_areas():
    """Weltstatus zählt gesicherte/instabile/verschlossene Gebiete unter allen bekannten Gebieten."""
    areas = [
        {**_BASE_AREA, "id": 1, "is_secured": True},
        {**_BASE_AREA, "id": 2, "is_unstable": True},
        {**_BASE_AREA, "id": 3, "unlocked": False},
    ]
    state = build_start_state(areas)
    assert state["world_status"] == {"gesichert": 1, "instabil": 1, "verschlossen": 1}


def test_returning_quest_area_only_considers_unlocked_areas():
    """Ein gesperrtes Gebiet mit (theoretischem) Verfallswert 3 erscheint nie als Rückkehrer-Quest."""
    areas = [
        {**_BASE_AREA, "id": 1, "unlocked": False, "decay_pressure": 3, "base_stability": 5},
        {**_BASE_AREA, "id": 2, "decay_pressure": 3, "base_stability": 1},
    ]
    state = build_start_state(areas)
    assert state["returning_quest_area"]["id"] == 2
