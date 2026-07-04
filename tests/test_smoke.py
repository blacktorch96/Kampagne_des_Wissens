"""Smoke-Test für P0: Schema wird korrekt angelegt, FixedClock verhält sich wie erwartet."""

from datetime import datetime

from wissensmark.db.schema import SCHEMA_VERSION, get_schema_version

EXPECTED_TABLES = {
    "meta",
    "regions",
    "areas",
    "rooms",
    "cards",
    "questions",
    "content_mapping",
    "unit_sessions",
    "answers",
}


def test_schema_creates_all_tables(db_connection):
    """Nach create_schema existieren alle geplanten Tabellen."""
    cursor = db_connection.execute("SELECT name FROM sqlite_master WHERE type = 'table'")
    table_names = {row["name"] for row in cursor.fetchall()}
    assert EXPECTED_TABLES.issubset(table_names)


def test_schema_version_is_recorded(db_connection):
    """Die Schemaversion wird korrekt in der meta-Tabelle hinterlegt."""
    assert get_schema_version(db_connection) == SCHEMA_VERSION


def test_fixed_clock_returns_configured_time(fixed_clock):
    """FixedClock liefert exakt die eingestellte Zeit zurück, nicht die Systemzeit."""
    assert fixed_clock.now() == datetime(2026, 1, 1, 12, 0, 0)


def test_fixed_clock_advance_moves_time_forward(fixed_clock):
    """advance() verschiebt die eingestellte Zeit um die angegebene Anzahl Tage."""
    fixed_clock.advance(days=25)
    assert fixed_clock.now() == datetime(2026, 1, 26, 12, 0, 0)
