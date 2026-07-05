"""Stabilität: gespeicherte Basis-Stabilität und daraus abgeleitete effektive Stabilität.

effective_stability wird nie gespeichert (Umsetzungsplan Abschnitt 4: "eine
einzige Quelle der Wahrheit"), sondern immer aus base_stability und
decay_pressure berechnet.
"""

from __future__ import annotations

from wissensmark.game.rules_config import STABILITY_MAX, STABILITY_MIN


def effective_stability(base_stability: int, decay_pressure: int) -> int:
    """effective_stability = max(0, base_stability - decay_pressure)."""
    return max(0, base_stability - decay_pressure)


def apply_stability_delta(base_stability: int, delta: int) -> int:
    """Wendet eine Stabilitätsänderung an, geklemmt auf [STABILITY_MIN, STABILITY_MAX]."""
    return max(STABILITY_MIN, min(STABILITY_MAX, base_stability + delta))
