"""Clock-Abstraktion, damit Zeitverfall in der Engine ohne echtes Warten testbar ist."""

from __future__ import annotations

from datetime import datetime, timedelta
from typing import Protocol


class Clock(Protocol):
    """Schnittstelle für alles, was der Engine die aktuelle Zeit liefert."""

    def now(self) -> datetime:
        """Gibt die aktuelle Zeit zurück."""
        ...


class SystemClock:
    """Clock-Implementierung, die die echte Systemzeit liefert."""

    def now(self) -> datetime:
        """Gibt das Ergebnis von datetime.now() zurück."""
        return datetime.now()


class FixedClock:
    """Clock-Implementierung mit fest einstellbarer Zeit, für Tests und Zeitreisen."""

    def __init__(self, start: datetime) -> None:
        """Initialisiert die FixedClock mit einem festen Startzeitpunkt."""
        self._current = start

    def now(self) -> datetime:
        """Gibt die aktuell eingestellte Zeit zurück."""
        return self._current

    def advance(self, days: int = 0, hours: int = 0) -> None:
        """Verschiebt die eingestellte Zeit um die angegebene Dauer nach vorn."""
        self._current += timedelta(days=days, hours=hours)

    def set(self, value: datetime) -> None:
        """Setzt die aktuelle Zeit direkt auf einen neuen Wert."""
        self._current = value
