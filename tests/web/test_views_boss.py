"""Tests für Bosskampf und Gebietsabschluss (views_unit_start/step/result.py) - P7-DoD.

Nutzt die Fixture boss_client (tests/web/conftest.py): ein Gebiet mit 3 Räumen
à 4 aktive MC-Fragen (12 insgesamt), genug um den Boss nach drei perfekten
Encountern freizuschalten (Stabilität 3/5, AREA_BOSS_POOL_MIN=10).
"""

def test_boss_locked_initially_shows_reasons(boss_client):
    """Vor dem Spielen ist der Boss gesperrt; die Gebietsansicht nennt die fehlenden Bedingungen."""
    body = boss_client.get("/gebiet/1").get_data(as_text=True)
    assert "Testboss" in body
    assert "ist noch gesperrt" in body
    assert "Noch nicht alle Räume abgeschlossen (0 von 3)" in body
    assert "Stabilität zu niedrig (0/5" in body


def test_boss_start_redirects_to_area_while_locked(boss_client):
    """Ein direkter Aufruf von /boss/start ohne Freischaltung leitet zurück ins Gebiet, statt zu starten."""
    response = boss_client.get("/gebiet/1/boss/start")
    assert response.status_code == 302
    assert response.headers["Location"].endswith("/gebiet/1")


def test_boss_unlocked_after_three_rooms_shows_start_link(boss_client, unlock_boss):
    """Nach 3 abgeschlossenen Räumen mit Stabilität 3/5 ist der Boss freigeschaltet."""
    unlock_boss(boss_client)
    body = boss_client.get("/gebiet/1").get_data(as_text=True)
    assert "/gebiet/1/boss/start" in body
    assert "ist noch gesperrt" not in body


def test_boss_triumph_secures_area(boss_client, unlock_boss):
    """Bosskampf mit >= 80% korrekt: Gebiet wird gesichert (P7-DoD: entdeckt bis gesichert spielbar)."""
    unlock_boss(boss_client)
    boss_client.get("/gebiet/1/boss/start")

    step_body = boss_client.get("/einheit/schritt").get_data(as_text=True)
    assert "Bosskampf: Testboss" in step_body

    for _ in range(10):
        boss_client.get("/einheit/schritt")
        boss_client.post("/einheit/antwort", data={"antwort": "B"})

    result_body = boss_client.get("/einheit/schritt", follow_redirects=True).get_data(as_text=True)
    assert "Ergebnis: triumph" in result_body
    assert "besiegt" in result_body
    assert "Gebiet gesichert." in result_body

    area_body = boss_client.get("/gebiet/1").get_data(as_text=True)
    assert "status-gesichert" in area_body


def test_boss_failure_below_60_percent_sets_pressure_to_three_and_locks_boss(boss_client, unlock_boss):
    """Scheitern unter 60%: Gegnerdruck wird auf 3/3 gesetzt, Boss bleibt gesperrt (P7-DoD)."""
    unlock_boss(boss_client)
    boss_client.get("/gebiet/1/boss/start")

    for i in range(10):
        boss_client.get("/einheit/schritt")
        antwort = "B" if i < 4 else "A"  # 4 von 10 richtig = 40%
        boss_client.post("/einheit/antwort", data={"antwort": antwort})

    result_body = boss_client.get("/einheit/schritt", follow_redirects=True).get_data(as_text=True)
    assert "Ergebnis: zurueckgedraengt" in result_body
    assert "Gegnerdruck: 0/3 &rarr; 3/3" in result_body

    area_body = boss_client.get("/gebiet/1").get_data(as_text=True)
    assert "ist noch gesperrt" in area_body
    assert "Das Gebiet ist instabil (Gegnerdruck 3/3)" in area_body


def test_area_fortifies_after_later_success_and_masters_after_second(boss_client, unlock_boss):
    """Nach dem Sichern befestigt eine spätere erfolgreiche Wiederholung; eine zweite meistert bei Druck 0."""
    unlock_boss(boss_client)
    boss_client.get("/gebiet/1/boss/start")
    for _ in range(10):
        boss_client.get("/einheit/schritt")
        boss_client.post("/einheit/antwort", data={"antwort": "B"})
    boss_client.get("/einheit/schritt", follow_redirects=True)

    clock = boss_client.application.config["CLOCK"]
    clock.advance(days=1)

    boss_client.get("/raum/1/encounter/start")
    for _ in range(3):
        boss_client.get("/einheit/schritt")
        boss_client.post("/einheit/antwort", data={"antwort": "B"})
    body = boss_client.get("/einheit/schritt", follow_redirects=True).get_data(as_text=True)
    assert "Gebiet befestigt." in body

    clock.advance(days=1)
    boss_client.get("/raum/2/encounter/start")
    for _ in range(3):
        boss_client.get("/einheit/schritt")
        boss_client.post("/einheit/antwort", data={"antwort": "B"})
    body = boss_client.get("/einheit/schritt", follow_redirects=True).get_data(as_text=True)
    assert "Gebiet gemeistert." in body


def test_boss_stays_locked_until_all_rooms_are_completed_not_just_three(boss_four_rooms_client):
    """Regression: Ein Gebiet mit 4 Räumen darf den Boss erst nach ALLEN 4 freischalten, nicht schon nach 3."""
    for room_id in (1, 2, 3):
        boss_four_rooms_client.get(f"/raum/{room_id}/encounter/start")
        for _ in range(3):
            boss_four_rooms_client.get("/einheit/schritt")
            boss_four_rooms_client.post("/einheit/antwort", data={"antwort": "B"})
        boss_four_rooms_client.get("/einheit/schritt", follow_redirects=True)

    body_three_done = boss_four_rooms_client.get("/gebiet/1").get_data(as_text=True)
    assert "ist noch gesperrt" in body_three_done
    assert "Noch nicht alle Räume abgeschlossen (3 von 4)" in body_three_done

    boss_four_rooms_client.get("/raum/4/encounter/start")
    for _ in range(3):
        boss_four_rooms_client.get("/einheit/schritt")
        boss_four_rooms_client.post("/einheit/antwort", data={"antwort": "B"})
    boss_four_rooms_client.get("/einheit/schritt", follow_redirects=True)

    body_all_done = boss_four_rooms_client.get("/gebiet/1").get_data(as_text=True)
    assert "ist noch gesperrt" not in body_all_done
    assert "/gebiet/1/boss/start" in body_all_done
