"""SQLite-Schema: CREATE-Statements und Schemaversion (Umsetzungsplan Abschnitt 4)."""

import sqlite3

SCHEMA_VERSION = 1

_CREATE_META = """
CREATE TABLE IF NOT EXISTS meta (
    key TEXT PRIMARY KEY,
    value TEXT NOT NULL
);
"""

_CREATE_REGIONS = """
CREATE TABLE IF NOT EXISTS regions (
    id INTEGER PRIMARY KEY,
    external_id TEXT UNIQUE,
    title TEXT NOT NULL,
    game_name TEXT,
    source_file TEXT NOT NULL,
    unlock_mode TEXT NOT NULL DEFAULT 'first_three_then_previous_two',
    decay_mode TEXT NOT NULL DEFAULT 'simple_7_14_21',
    created_at TEXT NOT NULL,
    updated_at TEXT NOT NULL
);
"""

_CREATE_AREAS = """
CREATE TABLE IF NOT EXISTS areas (
    id INTEGER PRIMARY KEY,
    region_id INTEGER NOT NULL REFERENCES regions(id),
    external_id TEXT UNIQUE,
    title TEXT NOT NULL,
    game_name TEXT,
    boss_name TEXT,
    boss_question_count INTEGER NOT NULL DEFAULT 10,
    boss_max_errors INTEGER NOT NULL DEFAULT 2,
    order_index INTEGER NOT NULL,
    main_status TEXT NOT NULL DEFAULT 'entdeckt',
    base_stability INTEGER NOT NULL DEFAULT 0,
    active_pressure INTEGER NOT NULL DEFAULT 0,
    last_success_at TEXT,
    secured_at TEXT,
    is_archived INTEGER NOT NULL DEFAULT 0
);
"""

_CREATE_ROOMS = """
CREATE TABLE IF NOT EXISTS rooms (
    id INTEGER PRIMARY KEY,
    area_id INTEGER NOT NULL REFERENCES areas(id),
    external_id TEXT UNIQUE,
    title TEXT NOT NULL,
    game_name TEXT,
    encounter_name TEXT,
    preferred_unit TEXT,
    order_index INTEGER NOT NULL,
    is_completed INTEGER NOT NULL DEFAULT 0,
    is_archived INTEGER NOT NULL DEFAULT 0
);
"""

_CREATE_CARDS = """
CREATE TABLE IF NOT EXISTS cards (
    id INTEGER PRIMARY KEY,
    room_id INTEGER NOT NULL REFERENCES rooms(id),
    external_id TEXT UNIQUE,
    status TEXT NOT NULL DEFAULT 'active',
    front TEXT NOT NULL,
    back TEXT NOT NULL,
    origin TEXT NOT NULL DEFAULT 'markdown',
    content_hash TEXT NOT NULL,
    created_at TEXT NOT NULL,
    updated_at TEXT NOT NULL
);
"""

_CREATE_QUESTIONS = """
CREATE TABLE IF NOT EXISTS questions (
    id INTEGER PRIMARY KEY,
    room_id INTEGER NOT NULL REFERENCES rooms(id),
    external_id TEXT UNIQUE,
    qtype TEXT NOT NULL,
    status TEXT NOT NULL DEFAULT 'draft',
    question TEXT NOT NULL,
    options_json TEXT,
    answer TEXT NOT NULL,
    unit TEXT,
    tolerance REAL,
    difficulty INTEGER DEFAULT 1,
    tags TEXT,
    hint TEXT,
    explanation TEXT,
    origin TEXT NOT NULL DEFAULT 'markdown',
    source_card_id INTEGER REFERENCES cards(id),
    content_hash TEXT NOT NULL,
    created_at TEXT NOT NULL,
    updated_at TEXT NOT NULL
);
"""

_CREATE_CONTENT_MAPPING = """
CREATE TABLE IF NOT EXISTS content_mapping (
    id INTEGER PRIMARY KEY,
    object_type TEXT NOT NULL,
    object_id INTEGER NOT NULL,
    content_hash TEXT NOT NULL,
    source_file TEXT NOT NULL,
    position_path TEXT NOT NULL,
    last_seen_at TEXT NOT NULL
);
"""

_CREATE_UNIT_SESSIONS = """
CREATE TABLE IF NOT EXISTS unit_sessions (
    id INTEGER PRIMARY KEY,
    unit_type TEXT NOT NULL,
    area_id INTEGER NOT NULL REFERENCES areas(id),
    room_id INTEGER REFERENCES rooms(id),
    started_at TEXT NOT NULL,
    finished_at TEXT,
    result_category TEXT,
    score_correct INTEGER,
    score_total INTEGER,
    stability_delta INTEGER DEFAULT 0,
    pressure_delta INTEGER DEFAULT 0
);
"""

_CREATE_ANSWERS = """
CREATE TABLE IF NOT EXISTS answers (
    id INTEGER PRIMARY KEY,
    session_id INTEGER NOT NULL REFERENCES unit_sessions(id),
    question_id INTEGER REFERENCES questions(id),
    card_id INTEGER REFERENCES cards(id),
    given_answer TEXT,
    is_correct INTEGER,
    self_rating TEXT,
    answered_at TEXT NOT NULL
);
"""

_ALL_STATEMENTS = (
    _CREATE_META,
    _CREATE_REGIONS,
    _CREATE_AREAS,
    _CREATE_ROOMS,
    _CREATE_CARDS,
    _CREATE_QUESTIONS,
    _CREATE_CONTENT_MAPPING,
    _CREATE_UNIT_SESSIONS,
    _CREATE_ANSWERS,
)


def create_schema(connection: sqlite3.Connection) -> None:
    """Legt alle Tabellen an (falls nicht vorhanden) und schreibt die Schemaversion in meta."""
    for statement in _ALL_STATEMENTS:
        connection.execute(statement)
    connection.execute(
        "INSERT OR REPLACE INTO meta (key, value) VALUES ('schema_version', ?)",
        (str(SCHEMA_VERSION),),
    )
    connection.commit()


def get_schema_version(connection: sqlite3.Connection) -> int | None:
    """Liest die aktuell gespeicherte Schemaversion aus der meta-Tabelle, falls vorhanden."""
    cursor = connection.execute("SELECT value FROM meta WHERE key = 'schema_version'")
    row = cursor.fetchone()
    return int(row[0]) if row else None
