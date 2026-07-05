"""Bündelt die Einheiten-UI-Routen (auf views_unit_start/step/result.py verteilt) zu einem Blueprint."""

from __future__ import annotations

from wissensmark.web import views_unit_result, views_unit_start, views_unit_step  # noqa: F401
from wissensmark.web.unit_blueprint import bp

__all__ = ["bp"]
