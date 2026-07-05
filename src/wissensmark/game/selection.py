"""Fragen-/Kartenauswahl: Rotation (zuletzt gesehene nachrangig), Fehlerhistorie, Gebiets-Fallback.

Reine Funktionen über bereits abgerufene Zustände (Repos liefern Listen von
Mapping-artigen Zeilen mit "id"-Schlüssel, z. B. sqlite3.Row); die Engine
wählt nur noch aus, ohne selbst auf die DB zuzugreifen.
"""

from __future__ import annotations

from wissensmark.game.rules_config import FEHLERPFAD_QUESTIONS, KARTENRAST_CARDS


def select_rotated(candidates: list, recently_seen_ids: set[int], count: int) -> list:
    """Wählt bis zu `count` Elemente; zuletzt gesehene Elemente werden nachrangig behandelt."""
    fresh = [c for c in candidates if c["id"] not in recently_seen_ids]
    stale = [c for c in candidates if c["id"] in recently_seen_ids]
    return (fresh + stale)[:count]


def select_cards_with_area_fallback(
    room_cards: list, area_cards: list, recently_seen_ids: set[int], count: int = KARTENRAST_CARDS
) -> list:
    """Wählt Karten aus dem Raum; ergänzt bei zu wenigen Raum-Karten aus dem gesamten Gebiet.

    area_cards enthält alle Karten des Gebiets (inklusive der Raum-Karten);
    für den Fallback-Anteil werden nur die Karten außerhalb des Raums genutzt.
    """
    if len(room_cards) >= count:
        return select_rotated(room_cards, recently_seen_ids, count)

    room_ids = {c["id"] for c in room_cards}
    extra_pool = [c for c in area_cards if c["id"] not in room_ids]
    remaining = count - len(room_cards)
    extra = select_rotated(extra_pool, recently_seen_ids, remaining)
    return room_cards + extra


def select_error_history(error_answers: list, already_resolved_ids: set[int], count: int = FEHLERPFAD_QUESTIONS) -> list:
    """Wählt frühere Fehler für den Fehlerpfad.

    error_answers muss vom Aufrufer bereits nach Aktualität sortiert sein
    (jüngste zuerst); bereits erfolgreich wiederholte Fragen werden hier
    nachrangig behandelt, aber nicht ausgeschlossen.
    """
    unresolved = [a for a in error_answers if a["question_id"] not in already_resolved_ids]
    resolved = [a for a in error_answers if a["question_id"] in already_resolved_ids]
    return (unresolved + resolved)[:count]
