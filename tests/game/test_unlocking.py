"""Tests für game/unlocking.py: Gebietsfreischaltung und Boss-Freischaltung.

Die Szenariotabelle für boss_unlocked ist im Repo nirgends als eigenständige
"Beschlussfassung 2.0"-Datei vorhanden (nur die Formel im Umsetzungsplan
Abschnitt 5). Die 7 Zeilen hier sind daher aus dieser Formel selbst
abgeleitet und decken jede der vier Bedingungen einzeln ab (siehe lessons.md).
"""

import pytest

from wissensmark.game.unlocking import area_unlocked, boss_unlocked


@pytest.mark.parametrize("area_index", [1, 2, 3])
def test_first_three_areas_always_unlocked(area_index):
    """Die ersten drei Gebiete einer Region sind immer frei betretbar."""
    assert area_unlocked(area_index, previous_areas_secured=[]) is True


def test_fourth_area_unlocked_with_two_of_previous_three_secured():
    """Gebiet 4 wird freigeschaltet, wenn 2 der vorherigen 3 Gebiete gesichert sind."""
    assert area_unlocked(4, previous_areas_secured=[True, True, False]) is True


def test_fourth_area_locked_with_only_one_of_previous_three_secured():
    """Gebiet 4 bleibt gesperrt, wenn nur 1 der vorherigen 3 Gebiete gesichert ist."""
    assert area_unlocked(4, previous_areas_secured=[True, False, False]) is False


def test_only_last_three_previous_areas_count():
    """Nur die drei direkt vorherigen Gebiete zählen, ältere gesicherte Gebiete nicht."""
    all_secured_but_old = [True, True, False, False, False]
    assert area_unlocked(6, previous_areas_secured=all_secured_but_old) is False


BOSS_UNLOCK_SCENARIOS = [
    # completed_rooms, total_rooms, effective_stability, active_pressure, pool, expected
    (3, 3, 3, 0, 10, True),  # alle Bedingungen exakt an der Grenze erfüllt, alle 3 von 3 Räumen fertig
    (2, 3, 3, 0, 10, False),  # zu wenige abgeschlossene Räume (2 von 3)
    (3, 5, 3, 0, 10, False),  # 3 abgeschlossen, aber Gebiet hat 5 Räume insgesamt - noch nicht ALLE fertig
    (3, 3, 2, 0, 10, False),  # Stabilität unter 3/5
    (3, 3, 3, 3, 10, False),  # aktiver Druck bei 3 (Instabilität) sperrt den Boss
    (3, 3, 3, 0, 9, False),  # Fragenpool unter dem Minimum
    (5, 5, 5, 2, 15, True),  # komfortabel über allen Schwellen, alle 5 von 5 Räumen
    (3, 3, 3, 2, 10, True),  # aktiver Druck 2 ist noch erlaubt (< 3)
]


@pytest.mark.parametrize(("completed", "total", "stability", "pressure", "pool", "expected"), BOSS_UNLOCK_SCENARIOS)
def test_boss_unlocked_scenarios(completed, total, stability, pressure, pool, expected):
    """boss_unlocked gemäß Umsetzungsplan Abschnitt 5 plus 'alle Räume abgeschlossen'-Korrektur (siehe lessons.md)."""
    assert boss_unlocked(completed, total, stability, pressure, pool) is expected
