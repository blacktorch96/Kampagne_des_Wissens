"""Tests für die Review-Ansicht (views_review.py) - P9-DoD.

Nutzt die Fixture review_client (tests/web/conftest.py): ein Raum mit 1
aktiver und 3 draft-MC-Fragen (unter ROOM_MC_MIN=3 aktiven Fragen, Encounter
also zunächst nicht verfügbar).
"""


def test_review_list_shows_draft_questions_with_context(review_client):
    """Die Review-Liste zeigt alle draft-Fragen samt Gebiets-/Raumkontext."""
    body = review_client.get("/review").get_data(as_text=True)
    assert "Entwurf 1?" in body
    assert "Entwurf 2?" in body
    assert "Entwurf 3?" in body
    assert "Testgebiet" in body
    assert "Testraum" in body
    assert "Aktive Frage?" not in body


def test_draft_questions_do_not_count_toward_encounter_pool(review_client):
    """Vor der Freigabe zählen draft-Fragen nicht mit - Encounter bleibt unverfügbar (nur 1 aktive Frage < 3)."""
    body = review_client.get("/gebiet/1").get_data(as_text=True)
    assert "Encounter starten" not in body


def test_activating_drafts_makes_encounter_available_and_clears_review_list(review_client):
    """P9-DoD: Freigabe in der Review-Ansicht setzt Fragen auf active, sie erscheinen dann im Encounter-Pool."""
    review_ids = _draft_ids(review_client)
    assert len(review_ids) == 3

    for question_id in review_ids:
        response = review_client.post(f"/review/{question_id}/status", data={"status": "active"})
        assert response.status_code == 302

    body = review_client.get("/gebiet/1").get_data(as_text=True)
    assert "Encounter starten" in body

    review_body = review_client.get("/review").get_data(as_text=True)
    assert "Keine Fragen zur Prüfung" in review_body


def test_set_status_to_needs_review_keeps_it_in_review_list(review_client):
    """needs_review bleibt in der Review-Liste sichtbar (anders als active/disabled)."""
    question_id = _draft_ids(review_client)[0]
    review_client.post(f"/review/{question_id}/status", data={"status": "needs_review"})

    body = review_client.get("/review").get_data(as_text=True)
    assert "Status: needs_review" in body


def test_set_status_to_disabled_removes_it_from_review_list(review_client):
    """disabled verlässt die Review-Liste und bleibt aus jeder Lerneinheit ausgeschlossen."""
    question_id = _draft_ids(review_client)[0]
    review_client.post(f"/review/{question_id}/status", data={"status": "disabled"})

    body = review_client.get("/review").get_data(as_text=True)
    assert "Entwurf 1?" not in body


def test_invalid_status_value_is_rejected(review_client):
    """Ein nicht erlaubter Zielstatus wird mit 400 abgelehnt, statt ihn ungeprüft zu übernehmen."""
    question_id = _draft_ids(review_client)[0]
    response = review_client.post(f"/review/{question_id}/status", data={"status": "archived"})
    assert response.status_code == 400


def _draft_ids(client) -> list[int]:
    """Ermittelt die IDs der draft-Fragen über die DB direkt (Test-Hilfsfunktion)."""
    from flask import current_app

    from wissensmark.db.connection import get_connection

    with client.application.app_context():
        connection = get_connection(current_app.config["DB_PATH"])
        rows = connection.execute("SELECT id FROM questions WHERE status = 'draft' ORDER BY id").fetchall()
        connection.close()
        return [row["id"] for row in rows]
