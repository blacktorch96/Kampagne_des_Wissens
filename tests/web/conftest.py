"""Fixtures für Flask-Test-Client mit einer temporären DB und importierter Beispieldatei."""

import sqlite3
from datetime import datetime
from pathlib import Path

import pytest

from wissensmark.clock import FixedClock
from wissensmark.db.schema import create_schema
from wissensmark.importer.pipeline import import_file
from wissensmark.importer.pipeline_build import build_plan
from wissensmark.importer.pipeline_apply import apply_plan
from wissensmark.web import create_app

EXAMPLE_PATH = Path(__file__).resolve().parents[2] / "docs" / "konzept" / "05_beispiel_markdown_import.md"

PLAYABLE_MARKDOWN = """# Testmodul

## Testgebiet

```game
type: area
name: Testgebiet
boss: Testboss
```

### Testraum

```game
type: room
name: Testraum
encounter: Testgegner
preferred_unit: encounter
```

```question
type: multiple_choice
id: q1
status: active
question: Frage 1?
options:
  A: Falsch1
  B: Richtig1
answer: B
```

```question
type: multiple_choice
id: q2
status: active
question: Frage 2?
options:
  A: Richtig2
  B: Falsch2
answer: A
```

```question
type: multiple_choice
id: q3
status: active
question: Frage 3?
options:
  A: Falsch3
  B: Richtig3
answer: B
```

```card
id: c1
status: active
front: Karte1 vorne
back: Karte1 hinten
```

```card
id: c2
status: active
front: Karte2 vorne
back: Karte2 hinten
```

```card
id: c3
status: active
front: Karte3 vorne
back: Karte3 hinten
```

```card
id: c4
status: active
front: Karte4 vorne
back: Karte4 hinten
```

```card
id: c5
status: active
front: Karte5 vorne
back: Karte5 hinten
```

```question
type: calculation
id: calc1
status: active
question: Wie hoch ist der Wert?
answer: 25
unit: %
tolerance: 0.5
```
"""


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


@pytest.fixture
def app_with_playable_content(tmp_path):
    """Flask-App mit einer temporären DB, in die genug Fragen/Karten für echtes Spielen importiert wurden."""
    db_path = tmp_path / "playable.sqlite"
    connection = sqlite3.connect(db_path)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")
    create_schema(connection)

    clock = FixedClock(datetime(2026, 1, 1))
    plan = build_plan(connection, PLAYABLE_MARKDOWN, source_file="playable.md")
    apply_plan(connection, plan, clock)
    connection.close()

    app = create_app(clock=clock, db_path=db_path)
    app.config["TESTING"] = True
    return app


@pytest.fixture
def play_client(app_with_playable_content):
    """Liefert einen Flask-Test-Client für die App mit spielbarem Inhalt."""
    return app_with_playable_content.test_client()


def _boss_room_markdown(name: str) -> str:
    """Baut einen Raum mit 4 aktiven MC-Fragen (immer Antwort B), für den Boss-Fragenpool."""
    return f"""### {name}

```game
type: room
name: {name}
preferred_unit: encounter
```

```question
type: multiple_choice
id: {name}-q1
status: active
question: Frage 1?
options:
  A: Falsch
  B: Richtig
answer: B
```

```question
type: multiple_choice
id: {name}-q2
status: active
question: Frage 2?
options:
  A: Falsch
  B: Richtig
answer: B
```

```question
type: multiple_choice
id: {name}-q3
status: active
question: Frage 3?
options:
  A: Falsch
  B: Richtig
answer: B
```

```question
type: multiple_choice
id: {name}-q4
status: active
question: Frage 4?
options:
  A: Falsch
  B: Richtig
answer: B
```
"""


BOSS_READY_MARKDOWN = (
    "# Testmodul\n\n## Bossgebiet\n\n```game\ntype: area\nname: Bossgebiet\nboss: Testboss\n```\n\n"
    + _boss_room_markdown("Raum1")
    + _boss_room_markdown("Raum2")
    + _boss_room_markdown("Raum3")
)


@pytest.fixture
def app_with_boss_ready_content(tmp_path):
    """Flask-App mit einem Gebiet mit 3 Räumen à 4 MC-Fragen (12 aktive Fragen) - genug, um den Boss freizuschalten."""
    db_path = tmp_path / "boss.sqlite"
    connection = sqlite3.connect(db_path)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")
    create_schema(connection)

    clock = FixedClock(datetime(2026, 1, 1))
    plan = build_plan(connection, BOSS_READY_MARKDOWN, source_file="boss.md")
    apply_plan(connection, plan, clock)
    connection.close()

    app = create_app(clock=clock, db_path=db_path)
    app.config["TESTING"] = True
    return app


@pytest.fixture
def boss_client(app_with_boss_ready_content):
    """Liefert einen Flask-Test-Client für die App mit boss-bereitem Gebiet."""
    return app_with_boss_ready_content.test_client()


@pytest.fixture
def unlock_boss():
    """Liefert eine Funktion, die alle drei Räume perfekt durchspielt (Boss-Freischaltung, Stabilität 3/5)."""

    def _unlock(client) -> None:
        for room_id in (1, 2, 3):
            client.get(f"/raum/{room_id}/encounter/start")
            for _ in range(3):
                client.get("/einheit/schritt")
                client.post("/einheit/antwort", data={"antwort": "B"})
            client.get("/einheit/schritt", follow_redirects=True)

    return _unlock


BOSS_READY_MARKDOWN_FOUR_ROOMS = (
    "# Testmodul\n\n## Bossgebiet\n\n```game\ntype: area\nname: Bossgebiet\nboss: Testboss\n```\n\n"
    + _boss_room_markdown("Raum1")
    + _boss_room_markdown("Raum2")
    + _boss_room_markdown("Raum3")
    + _boss_room_markdown("Raum4")
)


@pytest.fixture
def app_with_boss_four_rooms_content(tmp_path):
    """Wie app_with_boss_ready_content, aber mit einem VIERTEN Raum - für den 'alle Räume'-Regressionstest."""
    db_path = tmp_path / "boss_four_rooms.sqlite"
    connection = sqlite3.connect(db_path)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")
    create_schema(connection)

    clock = FixedClock(datetime(2026, 1, 1))
    plan = build_plan(connection, BOSS_READY_MARKDOWN_FOUR_ROOMS, source_file="boss_four_rooms.md")
    apply_plan(connection, plan, clock)
    connection.close()

    app = create_app(clock=clock, db_path=db_path)
    app.config["TESTING"] = True
    return app


@pytest.fixture
def boss_four_rooms_client(app_with_boss_four_rooms_content):
    """Liefert einen Flask-Test-Client für die App mit vier Räumen im Bossgebiet."""
    return app_with_boss_four_rooms_content.test_client()


REVIEW_MARKDOWN = """# Testmodul

## Testgebiet

```game
type: area
name: Testgebiet
```

### Testraum

```game
type: room
name: Testraum
preferred_unit: encounter
```

```question
type: multiple_choice
id: q-active-1
status: active
question: Aktive Frage?
options:
  A: Falsch
  B: Richtig
answer: B
```

```question
type: multiple_choice
id: q-draft-1
status: draft
question: Entwurf 1?
options:
  A: Falsch
  B: Richtig
answer: B
```

```question
type: multiple_choice
id: q-draft-2
status: draft
question: Entwurf 2?
options:
  A: Falsch
  B: Richtig
answer: B
```

```question
type: multiple_choice
id: q-draft-3
status: draft
question: Entwurf 3?
options:
  A: Falsch
  B: Richtig
answer: B
```
"""


@pytest.fixture
def app_with_review_content(tmp_path):
    """Flask-App mit 1 aktiver und 3 draft-MC-Fragen in einem Raum - für die Review-Ansicht (P9)."""
    db_path = tmp_path / "review.sqlite"
    connection = sqlite3.connect(db_path)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")
    create_schema(connection)

    clock = FixedClock(datetime(2026, 1, 1))
    plan = build_plan(connection, REVIEW_MARKDOWN, source_file="review.md")
    apply_plan(connection, plan, clock)
    connection.close()

    app = create_app(clock=clock, db_path=db_path)
    app.config["TESTING"] = True
    return app


@pytest.fixture
def review_client(app_with_review_content):
    """Liefert einen Flask-Test-Client für die App mit draft-Fragen zur Review."""
    return app_with_review_content.test_client()
