"""Verwaltet den Workflow-Zustand einer laufenden Lerneinheit in der Flask-Session.

Die Session merkt sich nur, WELCHE Fragen/Karten in welcher Reihenfolge dran
sind und wie weit man ist - Historie und Endergebnis landen in der DB
(unit_sessions/answers). Ohne finished_at gilt eine Session als abgebrochen
(Umsetzungsplan Abschnitt 10): kein Wiederaufnehmen nach Browser-Neustart.
"""

from __future__ import annotations

from flask import session

_SESSION_KEY = "active_unit_run"


def start_run(*, session_id: int, unit_type: str, area_id: int, room_id: int | None, item_ids: list[int]) -> None:
    """Startet einen neuen Lerneinheiten-Durchlauf und speichert ihn in der Flask-Session."""
    session[_SESSION_KEY] = {
        "session_id": session_id,
        "unit_type": unit_type,
        "area_id": area_id,
        "room_id": room_id,
        "item_ids": item_ids,
        "current_index": 0,
        "correct_count": 0,
        "score": 0.0,
        "revealed": False,
    }


def get_active_run() -> dict | None:
    """Liefert den aktuell laufenden Durchlauf, oder None wenn keiner aktiv ist."""
    return session.get(_SESSION_KEY)


def advance(*, correct: bool | None = None, score_delta: float = 0.0) -> None:
    """Zählt die aktuelle Antwort/Bewertung und rückt zum nächsten Element vor."""
    run = session.get(_SESSION_KEY)
    if run is None:
        return
    if correct:
        run["correct_count"] += 1
    run["score"] += score_delta
    run["current_index"] += 1
    run["revealed"] = False
    session[_SESSION_KEY] = run


def reveal_card() -> None:
    """Markiert die aktuelle Karte als aufgedeckt (Kartenrast: Rückseite zeigen)."""
    run = session.get(_SESSION_KEY)
    if run is not None:
        run["revealed"] = True
        session[_SESSION_KEY] = run


def clear_run() -> None:
    """Beendet den aktiven Durchlauf (Session-Eintrag entfernen)."""
    session.pop(_SESSION_KEY, None)
