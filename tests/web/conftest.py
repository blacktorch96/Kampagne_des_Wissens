"""Fixtures für Flask-Test-Client mit einer temporären DB und importierter Beispieldatei."""

import sqlite3
from datetime import datetime
from pathlib import Path

import pytest

from wissensmark.clock import FixedClock
from wissensmark.db.schema import create_schema
from wissensmark.importer.pipeline import import_file
from wissensmark.web import create_app

EXAMPLE_PATH = Path(__file__).resolve().parents[2] / "docs" / "konzept" / "05_beispiel_markdown_import.md"


@pytest.fixture
def app_with_example(tmp_path):
    """Erstellt eine Flask-App mit temporärer Datei-DB, in die die Beispieldatei importiert wurde."""
    db_path = tmp_path / "test.sqlite"
    connection = sqlite3.connect(db_path)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")
    create_schema(connection)

    clock = FixedClock(datetime(2026, 1, 1))
    import_file(connection, EXAMPLE_PATH, clock)
    connection.close()

    app = create_app(clock=clock, db_path=db_path)
    app.config["TESTING"] = True
    return app


@pytest.fixture
def client(app_with_example):
    """Liefert einen Flask-Test-Client für die App mit importierter Beispieldatei."""
    return app_with_example.test_client()
