"""Baut die Import-Vorschau (ImportPlan): parst Markdown, matched gegen die DB, sammelt Warnungen.

Reine Lesezugriffe auf die DB - das eigentliche Schreiben übernimmt erst
pipeline_apply.py, nachdem der Nutzer die Vorschau bestätigt hat.
"""

from __future__ import annotations

import sqlite3

from wissensmark.db.repo_areas import get_area_by_position, get_areas_by_region
from wissensmark.db.repo_rooms import get_rooms_by_area
from wissensmark.db.repo_structure import get_region_by_source_file
from wissensmark.importer.block_parser import extract_blocks
from wissensmark.importer.content_hash import compute_hash
from wissensmark.importer.import_types import ImportPlan, ImportWarning, PlannedArea, PlannedRegion
from wissensmark.importer.matcher import match_structural
from wissensmark.importer.md_parser import AreaNode, RegionNode, parse_markdown
from wissensmark.importer.pipeline_build_room import build_room_plan
from wissensmark.importer.pipeline_context import BuildContext
from wissensmark.importer.validator import validate_area_boss_pool

DEFAULT_UNLOCK_MODE = "first_three_then_previous_two"
DEFAULT_DECAY_MODE = "simple_7_14_21"


def build_plan(connection: sqlite3.Connection, text: str, source_file: str) -> ImportPlan:
    """Parst den Markdown-Text und baut daraus die vollständige Import-Vorschau."""
    doc = parse_markdown(text)
    ctx = BuildContext(connection=connection)

    region_node = doc.regions[0] if doc.regions else RegionNode(title="")
    if len(doc.regions) > 1:
        ctx.warnings.append(
            ImportWarning(
                "warning",
                "Mehrere Regionen (H1) je Datei werden nicht unterstützt; nur die erste wird importiert.",
                "1",
            )
        )

    region_plan = _build_region_plan(ctx, doc.frontmatter, region_node, source_file)

    return ImportPlan(
        source_file=source_file,
        region=region_plan,
        warnings=ctx.warnings,
        archived_area_ids=ctx.archived_area_ids,
        archived_room_ids=ctx.archived_room_ids,
        archived_question_ids=ctx.archived_question_ids,
        archived_card_ids=ctx.archived_card_ids,
    )


def _build_region_plan(
    ctx: BuildContext, frontmatter: dict[str, str], region_node: RegionNode, source_file: str
) -> PlannedRegion:
    """Matcht die Region über source_file und baut rekursiv ihre Gebiete."""
    game_name = frontmatter.get("game_region") or region_node.title
    unlock_mode = frontmatter.get("unlock_mode") or DEFAULT_UNLOCK_MODE
    decay_mode = frontmatter.get("decay_mode") or DEFAULT_DECAY_MODE
    new_hash = compute_hash(
        {"title": region_node.title, "game_name": game_name, "unlock_mode": unlock_mode, "decay_mode": decay_mode}
    )

    existing_row = get_region_by_source_file(ctx.connection, source_file)
    existing = None
    if existing_row is not None:
        existing_hash = compute_hash(
            {
                "title": existing_row["title"],
                "game_name": existing_row["game_name"],
                "unlock_mode": existing_row["unlock_mode"],
                "decay_mode": existing_row["decay_mode"],
            }
        )
        existing = (existing_row["id"], existing_hash)
    action, existing_id = match_structural(existing, new_hash)

    region_plan = PlannedRegion(
        title=region_node.title,
        action=action,
        existing_id=existing_id,
        frontmatter={"game_name": game_name, "unlock_mode": unlock_mode, "decay_mode": decay_mode},
    )

    kept_area_indexes: set[int] = set()
    for area_index, area_node in enumerate(region_node.areas, start=1):
        region_plan.areas.append(_build_area_plan(ctx, area_node, area_index, existing_id))
        kept_area_indexes.add(area_index)

    if existing_id is not None:
        existing_areas = get_areas_by_region(ctx.connection, existing_id)
        ctx.archived_area_ids.extend(
            row["id"] for row in existing_areas if row["order_index"] not in kept_area_indexes
        )

    return region_plan


def _build_area_plan(ctx: BuildContext, area_node: AreaNode, area_index: int, region_id: int | None) -> PlannedArea:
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
    kept_room_indexes: set[int] = set()
    for room_index, room_node in enumerate(area_node.rooms, start=1):
        room_plan, active_count = build_room_plan(ctx, room_node, room_index, existing_id, position_path)
        area_plan.rooms.append(room_plan)
        kept_room_indexes.add(room_index)
        total_active_questions += active_count

    if existing_id is not None:
        existing_rooms = get_rooms_by_area(ctx.connection, existing_id)
        ctx.archived_room_ids.extend(
            row["id"] for row in existing_rooms if row["order_index"] not in kept_room_indexes
        )

    warning = validate_area_boss_pool(total_active_questions, area_node.title, position_path)
    if warning:
        ctx.warnings.append(warning)

    return area_plan
