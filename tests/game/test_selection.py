"""Tests für game/selection.py: Rotation, Kartenauswahl mit Gebiets-Fallback, Fehlerhistorie."""

from wissensmark.game.selection import (
    select_cards_with_area_fallback,
    select_error_history,
    select_rotated,
)


def _items(*ids: int) -> list:
    """Baut einfache id-Mappings für Rotationstests."""
    return [{"id": i} for i in ids]


def test_select_rotated_prefers_unseen_items():
    """Zuletzt gesehene Elemente werden ans Ende sortiert und nachrangig ausgewählt."""
    candidates = _items(1, 2, 3, 4)
    result = select_rotated(candidates, recently_seen_ids={1, 2}, count=2)
    assert [item["id"] for item in result] == [3, 4]


def test_select_rotated_fills_up_with_recently_seen_if_needed():
    """Reichen frische Elemente nicht aus, werden zuletzt gesehene ergänzend genutzt."""
    candidates = _items(1, 2, 3)
    result = select_rotated(candidates, recently_seen_ids={1, 2}, count=3)
    assert [item["id"] for item in result] == [3, 1, 2]


def test_select_cards_uses_room_cards_when_enough_available():
    """Bei mindestens 5 Raum-Karten wird ausschließlich aus dem Raum gewählt."""
    room_cards = _items(1, 2, 3, 4, 5)
    area_cards = room_cards + _items(6, 7)
    result = select_cards_with_area_fallback(room_cards, area_cards, recently_seen_ids=set(), count=5)
    assert {c["id"] for c in result} == {1, 2, 3, 4, 5}


def test_select_cards_falls_back_to_area_when_room_has_too_few():
    """Unter 5 Raum-Karten wird mit Gebiets-Karten (ohne Duplikate) aufgefüllt."""
    room_cards = _items(1, 2)
    area_cards = room_cards + _items(3, 4, 5)
    result = select_cards_with_area_fallback(room_cards, area_cards, recently_seen_ids=set(), count=5)
    assert len(result) == 5
    assert {1, 2}.issubset({c["id"] for c in result})


def test_select_error_history_prioritizes_unresolved_recent_errors():
    """Bereits erfolgreich wiederholte Fragen werden bei der Fehlerpfad-Auswahl nachrangig behandelt."""
    error_answers = [
        {"question_id": 10},  # jüngster Fehler, bereits gelöst
        {"question_id": 11},  # noch offen
        {"question_id": 12},  # noch offen
        {"question_id": 13},  # noch offen
    ]
    result = select_error_history(error_answers, already_resolved_ids={10}, count=3)
    ids = [a["question_id"] for a in result]
    assert ids == [11, 12, 13]
    assert 10 not in ids
