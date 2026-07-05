"""Stellt sicher, dass die SQLite-Datenbank existiert und das aktuelle Schema hat."""

from __future__ import annotations

from pathlib import Path

from wissensmark.db.connection import get_connection
from wissensmark.db.schema import create_schema


def ensure_database(db_path: Path) -> None:
    """Öffnet (und erzeugt bei Bedarf) die Datenbank unter db_path und legt das Schema an.

    create_schema ist idempotent (CREATE TABLE IF NOT EXISTS), daher ist es
    unbedenklich, dies bei jedem Programmstart erneut aufzurufen.
    """
    connection = get_connection(db_path)
    create_schema(connection)
    connection.close()
