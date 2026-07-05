"""Baut die Vorschau für ein Gebiet: Matching der Gebiets-Position plus seiner Räume."""

from __future__ import annotations

from wissensmark.db.repo_areas import get_area_by_position
from wissensmark.db.repo_rooms import get_rooms_by_area
from wissensmark.importer.block_parser import extract_blocks
from wissensmark.importer.content_hash import compute_hash
from wissensmark.importer.import_types import PlannedArea
from wissensmark.importer.matcher import match_structural
from wissensmark.importer.md_parser import AreaNode
from wissensmark.importer.pipeline_build_room import build_room_plan
from wissensmark.importer.pipeline_context import BuildContext
from wissensmark.importer.validator import validate_area_boss_pool


def build_area_plan(ctx: BuildContext, area_node: AreaNode, area_index: int, region_id: int | None) -> PlannedArea:
    """Matcht ein Gebiet über seine Position und baut rekursiv seine Räume."""
    position_path = str(area_index)
    result = extract_blocks(area_node.body_lines)
    game_fields = result.game_block.fields if result.game_block else {}
    game_name = game_fields.get("name")
    boss_name = game_fields.get("boss")
    new_hash = compute_hash({"title": area_node.title, "game_name": game_name, "boss_name": boss_name})

    existing_row = get_area_by_position(ctx.connection, region_id, area_index) if region_id is not None else None
    existing = None
    if existing_row is not None:
        existing_hash = compute_hash(
            {
                "title": existing_row["title"],
                "game_name": existing_row["game_name"],
                "boss_name": existing_row["boss_name"],
            }
        )
        existing = (existing_row["id"], existing_hash)
    action, existing_id = match_structural(existing, new_hash)

    area_plan = PlannedArea(
        position_path=position_path,
        order_index=area_index,
        title=area_node.title,
        action=action,
        existing_id=existing_id,
        game_fields={"game_name": game_name, "boss_name": boss_name},
    )

    total_active_questions = 0
    total_draft_questions = 0
    kept_room_indexes: set[int] = set()
    for room_index, room_node in enumerate(area_node.rooms, start=1):
        room_plan, active_count, draft_count = build_room_plan(ctx, room_node, room_index, existing_id, position_path)
        area_plan.rooms.append(room_plan)
        kept_room_indexes.add(room_index)
        total_active_questions += active_count
        total_draft_questions += draft_count

    if existing_id is not None:
        existing_rooms = get_rooms_by_area(ctx.connection, existing_id)
        ctx.archived_room_ids.extend(
            row["id"] for row in existing_rooms if row["order_index"] not in kept_room_indexes
        )

    warning = validate_area_boss_pool(
        total_active_questions, area_node.title, position_path, draft_pool_count=total_draft_questions
    )
    if warning:
        ctx.warnings.append(warning)

    return area_plan
