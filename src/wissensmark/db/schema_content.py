"""CREATE-Statements für cards, questions, content_mapping, unit_sessions, answers."""

CREATE_CARDS = """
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

CREATE_QUESTIONS = """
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

CREATE_CONTENT_MAPPING = """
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

CREATE_UNIT_SESSIONS = """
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

CREATE_ANSWERS = """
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

STATEMENTS = (CREATE_CARDS, CREATE_QUESTIONS, CREATE_CONTENT_MAPPING, CREATE_UNIT_SESSIONS, CREATE_ANSWERS)
