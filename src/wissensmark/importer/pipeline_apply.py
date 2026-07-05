"""Übernimmt einen bestätigten ImportPlan tatsächlich in die SQLite-Datenbank."""

from __future__ import annotations

import sqlite3

from wissensmark.clock import Clock
from wissensmark.db.repo_areas import upsert_area
from wissensmark.db.repo_cards import insert_card, update_card
from wissensmark.db.repo_common import mark_is_archived, mark_status_archived
from wissensmark.db.repo_questions import insert_question, update_question
from wissensmark.db.repo_rooms import upsert_room
from wissensmark.db.repo_structure import upsert_region
from wissensmark.importer.import_types import ImportPlan


def apply_plan(connection: sqlite3.Connection, plan: ImportPlan, clock: Clock) -> None:
    """Schreibt alle im Plan enthaltenen Änderungen in die Datenbank (ein Commit am Ende)."""
    now = clock.now().isoformat()
    region = plan.region
    region_id = upsert_region(
        connection,
        existing_id=region.existing_id,
        source_file=plan.source_file,
        title=region.title,
        game_name=region.frontmatter["game_name"],
        unlock_mode=region.frontmatter["unlock_mode"],
        decay_mode=region.frontmatter["decay_mode"],
        now=now,
    )

    for area in region.areas:
        area_id = upsert_area(
            connection,
            existing_id=area.existing_id,
            region_id=region_id,
            order_index=area.order_index,
            title=area.title,
            game_name=area.game_fields["game_name"],
            boss_name=area.game_fields["boss_name"],
        )
        _apply_rooms(connection, area, area_id, now)

    mark_is_archived(connection, "areas", plan.archived_area_ids)
    mark_is_archived(connection, "rooms", plan.archived_room_ids)
    mark_status_archived(connection, "questions", plan.archived_question_ids)
    mark_status_archived(connection, "cards", plan.archived_card_ids)
    connection.commit()


def _apply_rooms(connection: sqlite3.Connection, area, area_id: int, now: str) -> None:
    """Schreibt alle Räume eines Gebiets sowie deren Fragen und Karten."""
    for room in area.rooms:
        room_id = upsert_room(
            connection,
            existing_id=room.existing_id,
            area_id=area_id,
            order_index=room.order_index,
            title=room.title,
            game_name=room.game_fields["game_name"],
            encounter_name=room.game_fields["encounter_name"],
            preferred_unit=room.game_fields["preferred_unit"],
        )
        for question in room.questions:
            if question.existing_id is None:
                insert_question(connection, room_id=room_id, fields=question.fields, now=now)
            else:
                update_question(
                    connection, question_id=question.existing_id, room_id=room_id, fields=question.fields, now=now
                )
        for card in room.cards:
            if card.existing_id is None:
                insert_card(connection, room_id=room_id, fields=card.fields, now=now)
            else:
                update_card(connection, card_id=card.existing_id, room_id=room_id, fields=card.fields, now=now)
