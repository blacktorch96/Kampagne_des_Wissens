"""Aufbau von SQLite-Verbindungen."""

import sqlite3
from pathlib import Path

from wissensmark.config import DB_PATH


def get_connection(db_path: Path = DB_PATH) -> sqlite3.Connection:
    """Öffnet eine SQLite-Verbindung mit Row-Factory und aktivierten Foreign Keys."""
    db_path.parent.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(db_path)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")
    return connection
