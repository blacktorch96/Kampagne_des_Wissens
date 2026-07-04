"""Gemeinsame Fixtures: In-Memory-Datenbank mit Schema und FixedClock."""

import sqlite3
from datetime import datetime

import pytest

from wissensmark.clock import FixedClock
from wissensmark.db.schema import create_schema


@pytest.fixture
def db_connection():
    """Liefert eine In-Memory-SQLite-Verbindung mit bereits angelegtem Schema."""
    connection = sqlite3.connect(":memory:")
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")
    create_schema(connection)
    yield connection
    connection.close()


@pytest.fixture
def fixed_clock():
    """Liefert eine FixedClock mit festem Startzeitpunkt für deterministische Tests."""
    return FixedClock(datetime(2026, 1, 1, 12, 0, 0))
