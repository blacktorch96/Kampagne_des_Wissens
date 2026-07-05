"""Tests für game/area_status.py: Statusübergänge sichern -> befestigen -> meistern."""

from datetime import datetime

from wissensmark.game.area_status import (
    enter_area,
    fortify_area_if_eligible,
    master_area_if_eligible,
    secure_area,
)


def test_enter_area_returns_betreten():
    """Die erste Lernaktion setzt den Status auf 'betreten'."""
    assert enter_area() == "betreten"


def test_secure_area_returns_gesichert():
    """Ein bestandener Boss setzt den Status auf 'gesichert'."""
    assert secure_area() == "gesichert"


def test_fortify_after_one_day_succeeds():
    """Eine erfolgreiche Wiederholung mindestens 1 Tag nach dem Sichern befestigt das Gebiet."""
    secured_at = datetime(2026, 1, 1)
    success_at = datetime(2026, 1, 2)
    assert fortify_area_if_eligible(secured_at, success_at) == "befestigt"


def test_fortify_same_day_does_not_succeed():
    """Eine Wiederholung am selben Tag wie das Sichern befestigt das Gebiet noch nicht."""
    secured_at = datetime(2026, 1, 1, 9, 0)
    success_at = datetime(2026, 1, 1, 18, 0)
    assert fortify_area_if_eligible(secured_at, success_at) is None


def test_fortify_before_securing_is_invalid():
    """Ein Erfolg vor dem Sichern kann nicht zur Befestigung führen."""
    secured_at = datetime(2026, 1, 5)
    success_at = datetime(2026, 1, 1)
    assert fortify_area_if_eligible(secured_at, success_at) is None


def test_master_with_two_repeats_and_zero_pressure_succeeds():
    """Zwei spätere erfolgreiche Wiederholungen bei Druck 0 meistern das Gebiet."""
    assert master_area_if_eligible(later_successful_repeats=2, active_pressure=0) == "gemeistert"


def test_master_fails_with_only_one_repeat():
    """Nur eine spätere Wiederholung reicht nicht zum Meistern."""
    assert master_area_if_eligible(later_successful_repeats=1, active_pressure=0) is None


def test_master_fails_with_remaining_pressure():
    """Verbleibender Gegnerdruck verhindert das Meistern, selbst mit genug Wiederholungen."""
    assert master_area_if_eligible(later_successful_repeats=3, active_pressure=1) is None
