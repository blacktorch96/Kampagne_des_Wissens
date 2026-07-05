"""CREATE-Statements für meta, regions, areas, rooms (Umsetzungsplan Abschnitt 4)."""

CREATE_META = """
CREATE TABLE IF NOT EXISTS meta (
    key TEXT PRIMARY KEY,
    value TEXT NOT NULL
);
"""

CREATE_REGIONS = """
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

CREATE_AREAS = """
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

CREATE_ROOMS = """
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

STATEMENTS = (CREATE_META, CREATE_REGIONS, CREATE_AREAS, CREATE_ROOMS)
