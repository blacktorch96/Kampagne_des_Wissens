"""Tests für game/pressure.py: Zeitverfall-Grenzwerte, sichtbarer Druck, Instabilität."""

from datetime import datetime

import pytest

from wissensmark.game.pressure import (
    apply_pressure_delta,
    decay_pressure,
    decay_pressure_for_days,
    display_pressure,
    is_unstable,
)


@pytest.mark.parametrize(
    ("days", "expected"),
    [
        (0, 0),
        (6, 0),
        (7, 1),
        (13, 1),
        (14, 2),
        (20, 2),
        (21, 3),
        (100, 3),
    ],
)
def test_decay_pressure_thresholds(days, expected):
    """Zeitverfall-Grenzwerte exakt an den Tagen 6/7/13/14/20/21 (01_spielmechaniken.md)."""
    assert decay_pressure_for_days(days) == expected


def test_decay_pressure_none_when_never_succeeded():
    """Ohne last_success_at gibt es keinen Zeitverfall-Druck."""
    assert decay_pressure_for_days(None) == 0


def test_decay_pressure_computed_from_clock_and_last_success():
    """decay_pressure berechnet die Tage aus now und last_success_at (keine additive Erhöhung)."""
    now = datetime(2026, 1, 22)
    last_success = datetime(2026, 1, 1)
    assert decay_pressure(now, last_success) == 3


def test_decay_pressure_none_last_success_returns_zero():
    """Ohne jemals erfolgreiche Aktion (last_success_at=None) ist der Zeitverfall 0."""
    assert decay_pressure(datetime(2026, 1, 22), None) == 0


@pytest.mark.parametrize(
    ("active", "decay", "expected"),
    [
        (0, 0, 0),
        (1, 0, 1),
        (0, 2, 2),
        (2, 1, 2),
        (1, 3, 3),
    ],
)
def test_display_pressure_examples_from_concept_table(active, decay, expected):
    """Beispieltabelle aus 01_spielmechaniken.md: display_pressure = max(active, decay)."""
    assert display_pressure(active, decay) == expected


def test_is_unstable_true_at_threshold():
    """Ein Gebiet ist instabil, sobald der sichtbare Druck 3 erreicht."""
    assert is_unstable(active_pressure=3, decay=0) is True
    assert is_unstable(active_pressure=0, decay=3) is True


def test_is_unstable_false_below_threshold():
    """Unter Druck 3 gilt ein Gebiet nicht als instabil."""
    assert is_unstable(active_pressure=2, decay=2) is False


def test_apply_pressure_delta_clamped_at_max():
    """Aktiver Druck wird nicht über 3 hinaus erhöht."""
    assert apply_pressure_delta(3, 1) == 3


def test_apply_pressure_delta_clamped_at_min():
    """Aktiver Druck wird nicht unter 0 gesenkt."""
    assert apply_pressure_delta(0, -1) == 0
