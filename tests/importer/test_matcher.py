"""Tests für importer/matcher.py: reine Entscheidungsfunktionen ohne DB-Zugriff."""

from wissensmark.importer.matcher import match_content, match_structural


def test_structural_new_when_no_existing_position():
    """Ohne existierende Zeile an dieser Position ist die Aktion 'new'."""
    action, existing_id = match_structural(None, "hash-a")
    assert action == "new"
    assert existing_id is None


def test_structural_unchanged_when_hash_matches():
    """Gleicher Hash an gefundener Position -> 'unchanged', ID bleibt erhalten."""
    action, existing_id = match_structural((42, "hash-a"), "hash-a")
    assert action == "unchanged"
    assert existing_id == 42


def test_structural_updated_when_hash_differs():
    """Andere Inhalte an gefundener Position -> 'updated', ID bleibt trotzdem erhalten."""
    action, existing_id = match_structural((42, "hash-old"), "hash-new")
    assert action == "updated"
    assert existing_id == 42


def test_content_new_when_no_candidates():
    """Ohne ID- oder Hash-Treffer ist die Aktion 'new'."""
    action, existing_id = match_content("hash-a", by_external_id=None, by_hash_in_room=None)
    assert action == "new"
    assert existing_id is None


def test_content_matches_by_external_id_first():
    """Ein ID-Treffer hat Vorrang vor einem Hash-Treffer."""
    action, existing_id = match_content(
        "hash-new", by_external_id=(7, "hash-old"), by_hash_in_room=(99, "hash-new")
    )
    assert action == "updated"
    assert existing_id == 7


def test_content_by_external_id_unchanged_when_hash_matches():
    """ID-Treffer mit identischem Hash -> 'unchanged'."""
    action, existing_id = match_content("hash-a", by_external_id=(7, "hash-a"), by_hash_in_room=None)
    assert action == "unchanged"
    assert existing_id == 7


def test_content_falls_back_to_hash_in_room_without_id():
    """Ohne ID-Treffer, aber mit Hash-Treffer im Raum -> 'unchanged'."""
    action, existing_id = match_content("hash-a", by_external_id=None, by_hash_in_room=(13, "hash-a"))
    assert action == "unchanged"
    assert existing_id == 13


def test_content_without_id_and_changed_text_is_new_not_updated():
    """Ohne externe ID führt geänderter Inhalt zu 'new', nicht zu 'updated' (kein Verlauf ohne ID)."""
    action, existing_id = match_content("hash-changed", by_external_id=None, by_hash_in_room=None)
    assert action == "new"
    assert existing_id is None
