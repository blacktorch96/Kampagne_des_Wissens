"""Baut die Import-Vorschau (ImportPlan): parst Markdown, matched gegen die DB, sammelt Warnungen.

Reine Lesezugriffe auf die DB - das eigentliche Schreiben übernimmt erst
pipeline_apply.py, nachdem der Nutzer die Vorschau bestätigt hat.
"""

from __future__ import annotations

import sqlite3

from wissensmark.db.repo_areas import get_areas_by_region
from wissensmark.db.repo_structure import get_region_by_source_file
from wissensmark.importer.content_hash import compute_hash
from wissensmark.importer.import_types import ImportPlan, ImportWarning, PlannedRegion
from wissensmark.importer.matcher import match_structural
from wissensmark.importer.md_parser import RegionNode, parse_markdown
from wissensmark.importer.pipeline_build_area import build_area_plan
from wissensmark.importer.pipeline_context import BuildContext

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
        region_plan.areas.append(build_area_plan(ctx, area_node, area_index, existing_id))
        kept_area_indexes.add(area_index)

    if existing_id is not None:
        existing_areas = get_areas_by_region(ctx.connection, existing_id)
        ctx.archived_area_ids.extend(
            row["id"] for row in existing_areas if row["order_index"] not in kept_area_indexes
        )

    return region_plan
