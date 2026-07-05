"""Integrationstests der Import-Pipeline: P2-DoD-Szenarien gegen eine In-Memory-DB.

Nutzt die Fixtures db_connection (Schema fertig angelegt) und fixed_clock
aus tests/conftest.py.
"""

from wissensmark.importer.pipeline_apply import apply_plan
from wissensmark.importer.pipeline_build import build_plan

SOURCE_FILE = "test.md"

BASE_MARKDOWN = """---
title: Testmodul
game_region: Die Testmark
---

# Testmodul

## Aussagenlogik

```game
type: area
name: Ruinen der Aussagenlogik
boss: Implikationsdrache
```

Einleitungstext.

### Wahrheitstabellen

```game
type: room
name: Kammer der Wahrheitstabellen
encounter: Wahrheitswächter
preferred_unit: encounter
```

```card
id: card-001
status: active
front: Frage vorne?
back: Antwort hinten.
```

```question
type: multiple_choice
id: mc-001
status: active
question: Welche Aussage ist korrekt?
options:
  A: Erste Option
  B: Zweite Option
answer: B
```

```question
type: multiple_choice
status: active
question: Frage ohne externe ID?
options:
  A: X
  B: Y
answer: A
```
"""


def _all_actions(plan):
    """Sammelt alle Aktionen (region/area/room/question/card) eines Plans in einem Set."""
    actions = {plan.region.action}
    for area in plan.region.areas:
        actions.add(area.action)
        for room in area.rooms:
            actions.add(room.action)
            actions.update(q.action for q in room.questions)
            actions.update(c.action for c in room.cards)
    return actions


def test_first_import_creates_everything_as_new(db_connection, fixed_clock):
    """Der erste Import legt Region, Gebiet, Raum, Frage und Karte komplett neu an."""
    plan = build_plan(db_connection, BASE_MARKDOWN, SOURCE_FILE)
    assert _all_actions(plan) == {"new"}
    apply_plan(db_connection, plan, fixed_clock)

    regions = db_connection.execute("SELECT * FROM regions").fetchall()
    questions = db_connection.execute("SELECT * FROM questions").fetchall()
    cards = db_connection.execute("SELECT * FROM cards").fetchall()
    assert len(regions) == 1
    assert len(questions) == 2
    assert len(cards) == 1


def test_reimport_without_changes_is_fully_idempotent(db_connection, fixed_clock):
    """Reimport derselben Datei ohne Änderung erzeugt ausschließlich 'unchanged' und keine Archivierung."""
    plan1 = build_plan(db_connection, BASE_MARKDOWN, SOURCE_FILE)
    apply_plan(db_connection, plan1, fixed_clock)

    plan2 = build_plan(db_connection, BASE_MARKDOWN, SOURCE_FILE)
    assert _all_actions(plan2) == {"unchanged"}
    assert plan2.archived_area_ids == []
    assert plan2.archived_room_ids == []
    assert plan2.archived_question_ids == []
    assert plan2.archived_card_ids == []

    question_count_before = db_connection.execute("SELECT COUNT(*) FROM questions").fetchone()[0]
    apply_plan(db_connection, plan2, fixed_clock)
    question_count_after = db_connection.execute("SELECT COUNT(*) FROM questions").fetchone()[0]
    assert question_count_before == question_count_after


def test_editing_question_with_id_keeps_same_row_and_history(db_connection, fixed_clock):
    """Eine Frage mit externer ID wird bei Textänderung über die ID aktualisiert, die DB-ID bleibt stabil."""
    plan1 = build_plan(db_connection, BASE_MARKDOWN, SOURCE_FILE)
    apply_plan(db_connection, plan1, fixed_clock)
    before = db_connection.execute("SELECT id FROM questions WHERE external_id = 'mc-001'").fetchone()

    changed = BASE_MARKDOWN.replace(
        "question: Welche Aussage ist korrekt?", "question: Welche Aussage ist WIRKLICH korrekt?"
    )
    plan2 = build_plan(db_connection, changed, SOURCE_FILE)
    apply_plan(db_connection, plan2, fixed_clock)
    after = db_connection.execute("SELECT id, question FROM questions WHERE external_id = 'mc-001'").fetchone()

    assert after["id"] == before["id"]
    assert after["question"] == "Welche Aussage ist WIRKLICH korrekt?"


def test_removing_question_archives_it_instead_of_deleting(db_connection, fixed_clock):
    """Eine aus dem Markdown entfernte Frage wird beim Reimport archiviert, nicht gelöscht."""
    plan1 = build_plan(db_connection, BASE_MARKDOWN, SOURCE_FILE)
    apply_plan(db_connection, plan1, fixed_clock)
    before_id = db_connection.execute("SELECT id FROM questions WHERE external_id = 'mc-001'").fetchone()["id"]

    mc_001_block = (
        "```question\ntype: multiple_choice\nid: mc-001\nstatus: active\n"
        "question: Welche Aussage ist korrekt?\noptions:\n  A: Erste Option\n  B: Zweite Option\n"
        "answer: B\n```\n\n"
    )
    assert mc_001_block in BASE_MARKDOWN
    without_question = BASE_MARKDOWN.replace(mc_001_block, "")
    assert "mc-001" not in without_question

    plan2 = build_plan(db_connection, without_question, SOURCE_FILE)
    assert before_id in plan2.archived_question_ids
    apply_plan(db_connection, plan2, fixed_clock)

    row = db_connection.execute("SELECT status FROM questions WHERE id = ?", (before_id,)).fetchone()
    assert row["status"] == "archived"
    still_exists = db_connection.execute("SELECT COUNT(*) FROM questions WHERE id = ?", (before_id,)).fetchone()[0]
    assert still_exists == 1


def test_question_without_id_becomes_new_on_content_change_not_updated(db_connection, fixed_clock):
    """Ohne externe ID wird eine geänderte Frage als neu behandelt, die alte Zeile wird archiviert."""
    plan1 = build_plan(db_connection, BASE_MARKDOWN, SOURCE_FILE)
    apply_plan(db_connection, plan1, fixed_clock)
    old_row = db_connection.execute(
        "SELECT id FROM questions WHERE question = 'Frage ohne externe ID?'"
    ).fetchone()

    changed = BASE_MARKDOWN.replace("question: Frage ohne externe ID?", "question: Komplett andere Frage?")
    plan2 = build_plan(db_connection, changed, SOURCE_FILE)

    id_less_questions = [q for q in plan2.region.areas[0].rooms[0].questions if q.fields["external_id"] is None]
    assert len(id_less_questions) == 1
    assert id_less_questions[0].action == "new"
    assert old_row["id"] in plan2.archived_question_ids


def test_renaming_area_title_preserves_area_id_and_game_progress(db_connection, fixed_clock):
    """Ein Titel-/Bossnamen-Fix im Gebiet erzeugt kein neues Gebiet, Spielfortschritt bleibt am area_id."""
    plan1 = build_plan(db_connection, BASE_MARKDOWN, SOURCE_FILE)
    apply_plan(db_connection, plan1, fixed_clock)
    area_id = db_connection.execute("SELECT id FROM areas").fetchone()["id"]

    db_connection.execute("UPDATE areas SET base_stability = 4, active_pressure = 1 WHERE id = ?", (area_id,))
    db_connection.commit()

    renamed = BASE_MARKDOWN.replace("boss: Implikationsdrache", "boss: Implikationsdrache (Tippfehler behoben)")
    plan2 = build_plan(db_connection, renamed, SOURCE_FILE)
    area_plan = plan2.region.areas[0]
    assert area_plan.action == "updated"
    assert area_plan.existing_id == area_id

    apply_plan(db_connection, plan2, fixed_clock)
    row = db_connection.execute("SELECT * FROM areas WHERE id = ?", (area_id,)).fetchone()
    assert row["base_stability"] == 4
    assert row["active_pressure"] == 1
    assert row["boss_name"] == "Implikationsdrache (Tippfehler behoben)"


def test_small_pool_triggers_warnings(db_connection, fixed_clock):
    """Ein Raum/Gebiet mit zu wenigen aktiven Fragen erzeugt die erwarteten Poolgrößen-Warnungen."""
    plan = build_plan(db_connection, BASE_MARKDOWN, SOURCE_FILE)
    messages = " ".join(w.message for w in plan.warnings)
    assert "Encounter nicht verfügbar" in messages
    assert "Boss nicht freischaltbar" in messages


def test_example_markdown_imports_without_errors(db_connection, fixed_clock):
    """docs/konzept/05_beispiel_markdown_import.md lässt sich vollständig importieren."""
    from pathlib import Path

    text = (
        Path(__file__).resolve().parents[2] / "docs" / "konzept" / "05_beispiel_markdown_import.md"
    ).read_text(encoding="utf-8")
    plan = build_plan(db_connection, text, "05_beispiel_markdown_import.md")
    apply_plan(db_connection, plan, fixed_clock)

    assert db_connection.execute("SELECT COUNT(*) FROM areas").fetchone()[0] == 2
    assert db_connection.execute("SELECT COUNT(*) FROM rooms").fetchone()[0] == 3
    assert db_connection.execute("SELECT COUNT(*) FROM questions").fetchone()[0] == 3
    assert db_connection.execute("SELECT COUNT(*) FROM cards").fetchone()[0] == 3
    errors = [w for w in plan.warnings if w.level == "error"]
    assert errors == []
