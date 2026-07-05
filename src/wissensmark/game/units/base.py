"""Gemeinsame Typen für Lerneinheiten-Ergebnisse (07_lerneinheiten.md: Ergebnis-Kategorien)."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Literal

ResultCategory = Literal["triumph", "erfolg", "rueckschlag", "zurueckgedraengt"]

# "Raum abschließen" (01_spielmechaniken.md) zählt schon ab Erfolg, nicht erst
# ab Triumph (Beispiel dort: "Encounter 2/3 richtig" = Erfolg = Raum
# abgeschlossen). Dieselbe Schwelle wird für last_success_at verwendet
# ("erfolgreiche Aktion setzt last_success_at auf heute").
SUCCESS_CATEGORIES = {"triumph", "erfolg"}


@dataclass
class UnitOutcome:
    """Ergebnis einer abgeschlossenen Lerneinheit: Kategorie plus Wirkung auf Stabilität/Druck.

    pressure_absolute überschreibt, falls gesetzt, die additive Wirkung von
    pressure_delta - wird nur beim Bosskampf-Zurückgedrängt-Fall gebraucht
    ("Gegnerdruck auf 3/3", keine relative Erhöhung).
    """

    category: ResultCategory
    stability_delta: int = 0
    pressure_delta: int = 0
    pressure_absolute: int | None = None
