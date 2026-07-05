"""Baut die Vorschau für einen Raum: Matching der Raum-Position plus seiner Fragen/Karten."""

from __future__ import annotations

from wissensmark.db.repo_cards import get_cards_by_room
from wissensmark.db.repo_questions import get_questions_by_room
from wissensmark.db.repo_rooms import get_room_by_position
from wissensmark.importer.block_parser import extract_blocks
from wissensmark.importer.content_hash import compute_hash
from wissensmark.importer.import_types import PlannedRoom
from wissensmark.importer.matcher import match_structural
from wissensmark.importer.md_parser import RoomNode
from wissensmark.importer.pipeline_build_content import build_card_plan, build_question_plan
from wissensmark.importer.pipeline_context import BuildContext
from wissensmark.importer.validator import validate_card, validate_question, validate_room_mc_pool


def build_room_plan(
    ctx: BuildContext, room_node: RoomNode, room_index: int, area_id: int | None, area_path: str
) -> tuple[PlannedRoom, int, int]:
    """Matcht einen Raum über seine Position, baut Fragen/Karten, liefert (Plan, aktive, Entwurfs-Fragen)."""
    position_path = f"{area_path}/{room_index}"
    result = extract_blocks(room_node.body_lines)
    game_fields = result.game_block.fields if result.game_block else {}
    game_name = game_fields.get("name")
    encounter_name = game_fields.get("encounter")
    preferred_unit = game_fields.get("preferred_unit")
    new_hash = compute_hash(
        {
            "title": room_node.title,
            "game_name": game_name,
            "encounter_name": encounter_name,
            "preferred_unit": preferred_unit,
        }
    )

    existing_row = get_room_by_position(ctx.connection, area_id, room_index) if area_id is not None else None
    existing = None
    if existing_row is not None:
        existing_hash = compute_hash(
            {
                "title": existing_row["title"],
                "game_name": existing_row["game_name"],
                "encounter_name": existing_row["encounter_name"],
                "preferred_unit": existing_row["preferred_unit"],
            }
        )
        existing = (existing_row["id"], existing_hash)
    action, existing_id = match_structural(existing, new_hash)

    room_plan = PlannedRoom(
        position_path=position_path,
        order_index=room_index,
        title=room_node.title,
        action=action,
        existing_id=existing_id,
        game_fields={"game_name": game_name, "encounter_name": encounter_name, "preferred_unit": preferred_unit},
    )

    counts = _fill_questions(ctx, room_plan, result.questions, existing_id)
    _fill_cards(ctx, room_plan, result.cards, existing_id)

    warning = validate_room_mc_pool(
        counts["active_mc"], room_node.title, position_path, draft_mc_count=counts["draft_mc"]
    )
    if warning:
        ctx.warnings.append(warning)

    return room_plan, counts["active_total"], counts["draft_total"]


def _fill_questions(ctx: BuildContext, room_plan: PlannedRoom, questions: list, room_id: int | None) -> dict[str, int]:
    """Baut alle Fragen-Pläne eines Raums, archiviert verschwundene, zählt aktive und Entwurfs-Fragen."""
    counts = {"active_mc": 0, "active_total": 0, "draft_mc": 0, "draft_total": 0}
    kept_ids: set[int] = set()

    for index, question in enumerate(questions, start=1):
        q_path = f"{room_plan.position_path}/question:{index}"
        ctx.warnings.extend(validate_question(question, q_path))
        planned = build_question_plan(ctx, question, room_id, q_path)
        room_plan.questions.append(planned)
        if planned.existing_id is not None:
            kept_ids.add(planned.existing_id)
        status = planned.fields["status"]
        if status in ("active", "draft"):
            prefix = "active" if status == "active" else "draft"
            counts[f"{prefix}_total"] += 1
            if planned.fields["qtype"] == "multiple_choice":
                counts[f"{prefix}_mc"] += 1

    if room_id is not None:
        existing_questions = get_questions_by_room(ctx.connection, room_id)
        ctx.archived_question_ids.extend(row["id"] for row in existing_questions if row["id"] not in kept_ids)

    return counts


def _fill_cards(ctx: BuildContext, room_plan: PlannedRoom, cards: list, room_id: int | None) -> None:
    """Baut alle Karten-Pläne eines Raums und archiviert verschwundene Karten."""
    kept_ids: set[int] = set()

    for index, card in enumerate(cards, start=1):
        c_path = f"{room_plan.position_path}/card:{index}"
        ctx.warnings.extend(validate_card(card, c_path))
        planned = build_card_plan(ctx, card, room_id, c_path)
        room_plan.cards.append(planned)
        if planned.existing_id is not None:
            kept_ids.add(planned.existing_id)

    if room_id is not None:
        existing_cards = get_cards_by_room(ctx.connection, room_id)
        ctx.archived_card_ids.extend(row["id"] for row in existing_cards if row["id"] not in kept_ids)
