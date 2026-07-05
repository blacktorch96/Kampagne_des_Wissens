"""Gegnerdruck: aktiver Druck (Fehler), Zeitverfall (decay) und sichtbarer (display) Druck.

Zeitverfall wird ausschließlich aus last_success_at berechnet, nie additiv
gespeichert - dieselbe Pause erhöht den Druck nie mehrfach (01_spielmechaniken.md).
"""

from __future__ import annotations

from datetime import datetime

from wissensmark.game.rules_config import (
    DECAY_THRESHOLDS,
    PRESSURE_MAX,
    PRESSURE_MIN,
    UNSTABLE_THRESHOLD,
)


def decay_pressure_for_days(days_since_last_success: int | None) -> int:
    """Leitet den Zeitverfall-Druck aus den Tagen seit last_success_at ab (Stufen 7/14/21)."""
    if days_since_last_success is None:
        return 0
    pressure = 0
    for threshold_days, level in sorted(DECAY_THRESHOLDS.items()):
        if days_since_last_success >= threshold_days:
            pressure = level
    return pressure


def decay_pressure(now: datetime, last_success_at: datetime | None) -> int:
    """Berechnet den Zeitverfall-Druck aus last_success_at und der aktuellen Zeit (via Clock)."""
    if last_success_at is None:
        return 0
    days = (now.date() - last_success_at.date()).days
    return decay_pressure_for_days(days)


def display_pressure(active_pressure: int, decay: int) -> int:
    """Sichtbarer Gegnerdruck: max(active_pressure, decay_pressure)."""
    return max(active_pressure, decay)


def is_unstable(active_pressure: int, decay: int) -> bool:
    """Ein Gebiet ist instabil, wenn der sichtbare Gegnerdruck >= UNSTABLE_THRESHOLD ist."""
    return display_pressure(active_pressure, decay) >= UNSTABLE_THRESHOLD


def apply_pressure_delta(active_pressure: int, delta: int) -> int:
    """Wendet eine Änderung des aktiven Gegnerdrucks an, geklemmt auf [PRESSURE_MIN, PRESSURE_MAX]."""
    return max(PRESSURE_MIN, min(PRESSURE_MAX, active_pressure + delta))
