"""Tests für die Startseite (views_map.py::world_map erweitert um Startseiten-Block) - P8-DoD."""


def test_start_shows_greeting_and_world_status(play_client):
    """Die Startseite zeigt Begrüßung, aktuelles Ziel und Weltstatus."""
    body = play_client.get("/").get_data(as_text=True)
    assert "Willkommen zurück, Wissensinquisitor." in body
    assert "Aktuelles Ziel" in body
    assert "Testgebiet" in body
    assert "Weltstatus" in body
    assert "0 Gebiet(e) gesichert" in body


def test_returning_quest_appears_after_25_days_and_disappears_after_kartenrast(play_client):
    """P8-DoD: 25 Tage vorspulen lässt die Rückkehrer-Quest erscheinen; Kartenrast setzt last_success_at zurück."""
    play_client.get("/raum/1/encounter/start")
    for antwort in ("B", "A", "B"):
        play_client.get("/einheit/schritt")
        play_client.post("/einheit/antwort", data={"antwort": antwort})
    play_client.get("/einheit/schritt", follow_redirects=True)

    body_before = play_client.get("/").get_data(as_text=True)
    assert "Rückkehrer-Quest" not in body_before

    clock = play_client.application.config["CLOCK"]
    clock.advance(days=25)

    body_decayed = play_client.get("/").get_data(as_text=True)
    assert "Rückkehrer-Quest" in body_decayed
    assert "Testgebiet braucht dich zurück" in body_decayed

    play_client.get("/raum/1/kartenrast/start")
    for _ in range(5):
        play_client.get("/einheit/schritt")
        play_client.get("/einheit/schritt/aufdecken")
        play_client.post("/einheit/antwort", data={"self_rating": "gewusst"})
    play_client.get("/einheit/schritt", follow_redirects=True)

    body_after = play_client.get("/").get_data(as_text=True)
    assert "Rückkehrer-Quest" not in body_after
