"""Smoke-Tests für die Gebietsansicht (views_area.py) - P5-DoD."""


def test_area_detail_shows_rooms_and_values(client):
    """Die Gebietsansicht zeigt Titel, Räume und Gegnernamen des ersten Gebiets korrekt."""
    response = client.get("/gebiet/1")
    assert response.status_code == 200
    body = response.get_data(as_text=True)
    assert "Ruinen der Aussagenlogik" in body
    assert "Wahrheitstabellen" in body
    assert "Implikation" in body
    assert "Wahrheitswächter" in body
    assert "Stabilität" in body
    assert "Gegnerdruck" in body


def test_area_detail_shows_second_area(client):
    """Auch das zweite Gebiet (Kennzahlen) ist über seine ID korrekt erreichbar."""
    response = client.get("/gebiet/2")
    assert response.status_code == 200
    body = response.get_data(as_text=True)
    assert "Hallen der Kennzahlen" in body
    assert "Kammer der Rendite" in body
    assert "Renditewyrm" in body
    assert "Rechenrätsel verfügbar" in body


def test_area_detail_returns_404_for_unknown_id(client):
    """Eine nicht existierende Gebiets-ID liefert 404 statt eines Absturzes."""
    response = client.get("/gebiet/9999")
    assert response.status_code == 404
