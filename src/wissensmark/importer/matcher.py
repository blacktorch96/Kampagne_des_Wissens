"""Reine Entscheidungsfunktionen für das Import-Matching (kein DB-Zugriff).

Fragen/Karten: externe ID zuerst, sonst Content-Hash innerhalb desselben Raums,
sonst neu. Ohne externe ID überlebt eine inhaltliche Änderung das Matching
nicht (das ist beabsichtigt, siehe 03_markdown_standard.md: "id: stabile
Referenz für Fortschritt und Verlauf").

Gebiete/Räume: die Identität steht bereits fest (Match über order_index in
db/repo_areas.py bzw. db/repo_rooms.py). Hier wird nur noch "geändert" vs.
"unverändert" bestimmt, damit Titel-/Namenskorrekturen den Spielfortschritt
nie verlieren (siehe lessons.md).
"""

from __future__ import annotations

from typing import Literal

Action = Literal["new", "updated", "unchanged"]


def match_structural(existing: tuple[int, str] | None, new_hash: str) -> tuple[Action, int | None]:
    """Gebiet/Raum wurde schon über die Position gefunden; der Hash bestimmt nur die Aktion."""
    if existing is None:
        return "new", None
    existing_id, existing_hash = existing
    return ("unchanged" if existing_hash == new_hash else "updated"), existing_id


def match_content(
    new_hash: str,
    by_external_id: tuple[int, str] | None,
    by_hash_in_room: tuple[int, str] | None,
) -> tuple[Action, int | None]:
    """Frage/Karte: ID-Treffer zuerst, sonst Hash-Treffer im selben Raum, sonst neu."""
    if by_external_id is not None:
        existing_id, existing_hash = by_external_id
        return ("unchanged" if existing_hash == new_hash else "updated"), existing_id
    if by_hash_in_room is not None:
        existing_id, _ = by_hash_in_room
        return "unchanged", existing_id
    return "new", None
