"""Tests für die Einheiten-UI (views_unit_start/step/result.py) - P6-DoD.

Nutzt die Fixture play_client (tests/web/conftest.py), deren Testdaten genug
Fragen/Karten pro Raum enthalten, um Encounter/Kartenrast/Rechenrätsel
tatsächlich spielen zu können (die docs/konzept-Beispieldatei reicht dafür
nicht aus, siehe ROOM_MC_MIN in rules_config.py).
"""


def test_area_view_links_to_available_units(play_client):
    """Die Gebietsansicht verlinkt Encounter/Kartenrast/Rechenrätsel/Fehlerpfad direkt."""
    response = play_client.get("/gebiet/1")
    body = response.get_data(as_text=True)
    assert "/raum/1/encounter/start" in body
    assert "/raum/1/kartenrast/start" in body
    assert "/raum/1/rechenraetsel/start" in body
    assert "/gebiet/1/fehlerpfad/start" in body


def test_encounter_full_playthrough_updates_stability_and_completes_room(play_client):
    """P6-DoD: Encounter spielen -> Stabilität/Druck ändern sich, Raum wird abgeschlossen, Empfehlung erscheint."""
    play_client.get("/raum/1/encounter/start")

    for answer in ("B", "A", "B"):  # q1->B, q2->A, q3->B sind laut Fixture alle richtig
        step_body = play_client.get("/einheit/schritt").get_data(as_text=True)
        assert "Frage" in step_body
        response = play_client.post("/einheit/antwort", data={"antwort": answer})
        assert response.status_code == 302

    result = play_client.get("/einheit/schritt", follow_redirects=True)
    body = result.get_data(as_text=True)

    assert "Ergebnis: triumph" in body
    assert "Stabilität: 0/5" in body and "1/5" in body
    assert "Raum abgeschlossen." in body
    assert "Empfohlene nächste Aktion" in body

    area_body = play_client.get("/gebiet/1").get_data(as_text=True)
    assert "status-betreten" in area_body
    assert "<dt>Stabilität</dt>" in area_body and "<dd>1/5</dd>" in area_body


def test_encounter_wrong_answers_increase_pressure_not_stability(play_client):
    """Bei 0/3 richtig steigt der Gegnerdruck, die Stabilität bleibt unverändert (Zurückgedrängt)."""
    play_client.get("/raum/1/encounter/start")
    for _ in range(3):
        play_client.get("/einheit/schritt")
        play_client.post("/einheit/antwort", data={"antwort": "X"})

    body = play_client.get("/einheit/schritt", follow_redirects=True).get_data(as_text=True)
    assert "Ergebnis: zurueckgedraengt" in body
    assert "Stabilität: 0/5" in body and "&rarr; 0/5" in body
    assert "Gegnerdruck: 0/3" in body and "&rarr; 2/3" in body


def test_wrong_multiple_choice_answer_shows_correct_option(play_client):
    """Nach einer falschen MC-Antwort wird der Buchstabe und Text der richtigen Option angezeigt."""
    play_client.get("/raum/1/encounter/start")
    play_client.get("/einheit/schritt")
    response = play_client.post("/einheit/antwort", data={"antwort": "X"}, follow_redirects=True)
    body = response.get_data(as_text=True)

    assert "Falsch." in body
    assert "Richtige Antwort: B – Richtig1" in body


def test_wrong_calculation_answer_shows_expected_value_with_unit(play_client):
    """Nach einer falschen Rechenantwort wird der erwartete Wert samt Einheit angezeigt."""
    play_client.get("/raum/1/rechenraetsel/start")
    play_client.get("/einheit/schritt")
    response = play_client.post("/einheit/antwort", data={"antwort": "0"}, follow_redirects=True)
    body = response.get_data(as_text=True)

    assert "Falsch." in body
    assert "Richtige Antwort: 25 %" in body


def test_correct_answer_shows_no_hint(play_client):
    """Bei einer richtigen Antwort erscheint keine 'Richtige Antwort'-Zeile."""
    play_client.get("/raum/1/encounter/start")
    play_client.get("/einheit/schritt")
    response = play_client.post("/einheit/antwort", data={"antwort": "B"}, follow_redirects=True)
    body = response.get_data(as_text=True)

    assert "Richtig." in body
    assert "Richtige Antwort" not in body


def test_kartenrast_full_playthrough(play_client):
    """Kartenrast: 5 Karten mit 'gewusst' bewerten ergibt Triumph."""
    play_client.get("/raum/1/kartenrast/start")

    for _ in range(5):
        front_body = play_client.get("/einheit/schritt").get_data(as_text=True)
        assert "Rückseite anzeigen" in front_body
        play_client.get("/einheit/schritt/aufdecken")
        back_body = play_client.get("/einheit/schritt").get_data(as_text=True)
        assert "card-back" in back_body
        play_client.post("/einheit/antwort", data={"self_rating": "gewusst"})

    body = play_client.get("/einheit/schritt", follow_redirects=True).get_data(as_text=True)
    assert "Ergebnis: triumph" in body
    assert "5 von 5" in body


def test_rechenraetsel_accepts_answer_with_comma_and_unit(play_client):
    """Rechenrätsel akzeptiert '25,0' als richtige Antwort für answer=25 (Zahlenparser aus P4)."""
    play_client.get("/raum/1/rechenraetsel/start")
    play_client.get("/einheit/schritt")
    play_client.post("/einheit/antwort", data={"antwort": "25,0"})

    body = play_client.get("/einheit/schritt", follow_redirects=True).get_data(as_text=True)
    assert "Ergebnis: triumph" in body
    assert "1 von 1" in body


def test_fehlerpfad_without_errors_redirects_to_area(play_client):
    """Ohne vorhandene Fehlerhistorie leitet der Fehlerpfad-Start zurück zur Gebietsansicht."""
    response = play_client.get("/gebiet/1/fehlerpfad/start")
    assert response.status_code == 302
    assert response.headers["Location"].endswith("/gebiet/1")


def test_fehlerpfad_picks_up_real_error(play_client):
    """Nach einer falschen Antwort taucht die betroffene Frage im Fehlerpfad wieder auf."""
    play_client.get("/raum/1/encounter/start")
    play_client.get("/einheit/schritt")
    play_client.post("/einheit/antwort", data={"antwort": "falsch"})
    play_client.post("/einheit/antwort", data={"antwort": "A"})
    play_client.post("/einheit/antwort", data={"antwort": "B"})
    play_client.get("/einheit/schritt", follow_redirects=True)

    response = play_client.get("/gebiet/1/fehlerpfad/start")
    assert response.status_code == 302
    assert "fehlerpfad/start" not in response.headers["Location"]

    body = play_client.get("/einheit/schritt").get_data(as_text=True)
    assert "Frage 1 von 1" in body


def test_step_without_active_run_redirects_to_map(play_client):
    """Ohne aktiven Durchlauf leitet /einheit/schritt zur Weltkarte um."""
    response = play_client.get("/einheit/schritt")
    assert response.status_code == 302
    assert response.headers["Location"] == "/"


def test_encounter_start_with_unknown_room_returns_404(play_client):
    """Ein Start für eine nicht existierende Raum-ID liefert 404."""
    response = play_client.get("/raum/9999/encounter/start")
    assert response.status_code == 404
