"""Smoke-Tests für die Weltkarte (views_map.py) - P5-DoD."""

from wissensmark.db.connection import get_connection
from wissensmark.db.repo_areas import upsert_area


def test_world_map_shows_both_areas_after_import(client):
    """Nach Import der Beispieldatei zeigt die Weltkarte beide Gebiete mit Namen."""
    response = client.get("/")
    assert response.status_code == 200
    body = response.get_data(as_text=True)
    assert "Ruinen der Aussagenlogik" in body
    assert "Hallen der Kennzahlen" in body


def test_world_map_shows_first_areas_as_unlocked(client):
    """Die ersten drei Gebiete (hier: beide vorhandenen) sind frei betretbar, kein Schloss-Symbol."""
    response = client.get("/")
    body = response.get_data(as_text=True)
    assert "🔒" not in body


def test_world_map_shows_locked_area_without_leaking_its_name(app_with_example):
    """Ein viertes Gebiet ohne genug gesicherte Vorgänger erscheint als 'Verschlossen', Name bleibt verborgen.

    Die Beispieldatei hat nur 2 Gebiete (order_index 1/2). Für einen echten
    Freischalt-Test ohne Lücke in order_index werden Gebiete 3 und 4 ergänzt
    (Position 3 ist noch frei, Position 4 braucht 2 von 3 gesicherten Vorgängern).
    """
    connection = get_connection(app_with_example.config["DB_PATH"])
    region_id = connection.execute("SELECT id FROM regions LIMIT 1").fetchone()["id"]
    upsert_area(
        connection, existing_id=None, region_id=region_id, order_index=3,
        title="Drittes Gebiet", game_name="Drittes Gebiet", boss_name=None,
    )
    upsert_area(
        connection, existing_id=None, region_id=region_id, order_index=4,
        title="Geheimes Gebiet", game_name="Verbotene Kammer", boss_name=None,
    )
    connection.commit()
    connection.close()

    response = app_with_example.test_client().get("/")
    body = response.get_data(as_text=True)
    assert "Verschlossen" in body
    assert "🔒" in body
    assert "Verbotene Kammer" not in body
    assert "Geheimes Gebiet" not in body
