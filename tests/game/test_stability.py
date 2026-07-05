"""Tests für game/stability.py: effektive Stabilität, Delta-Anwendung mit Klemmung."""

import pytest

from wissensmark.game.stability import apply_stability_delta, effective_stability


@pytest.mark.parametrize(
    ("base", "decay", "expected"),
    [
        (5, 0, 5),
        (5, 2, 3),
        (2, 3, 0),
        (0, 0, 0),
        (3, 5, 0),
    ],
)
def test_effective_stability(base, decay, expected):
    """effective_stability = max(0, base_stability - decay_pressure)."""
    assert effective_stability(base, decay) == expected


def test_apply_stability_delta_increases():
    """Ein positives Delta erhöht die Basis-Stabilität."""
    assert apply_stability_delta(2, 1) == 3


def test_apply_stability_delta_clamped_at_max():
    """Die Basis-Stabilität wird nicht über 5 hinaus erhöht."""
    assert apply_stability_delta(5, 1) == 5


def test_apply_stability_delta_clamped_at_min():
    """Die Basis-Stabilität wird nicht unter 0 gesenkt."""
    assert apply_stability_delta(0, -1) == 0
