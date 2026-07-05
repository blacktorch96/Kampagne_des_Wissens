"""Baut PlannedQuestion/PlannedCard: Felder normalisieren, matchen (ID -> Hash -> neu)."""

from __future__ import annotations

import json

from wissensmark.db.repo_cards import get_card_by_external_id, get_card_by_room_and_hash
from wissensmark.db.repo_questions import get_question_by_external_id, get_question_by_room_and_hash
from wissensmark.importer.blocks import CardBlock, QuestionBlock
from wissensmark.importer.content_hash import compute_hash
from wissensmark.importer.import_types import PlannedCard, PlannedQuestion
from wissensmark.importer.matcher import match_content
from wissensmark.importer.pipeline_context import BuildContext


def build_question_plan(
    ctx: BuildContext, question: QuestionBlock, room_id: int | None, position_path: str
) -> PlannedQuestion:
    """Normalisiert eine geparste Frage zu DB-Feldern und matcht sie gegen bestehende Fragen."""
    fields = {
        "external_id": question.id,
        "qtype": question.qtype,
        "status": question.status or "draft",
        "question": question.question,
        "options_json": json.dumps(question.options, ensure_ascii=False) if question.options else None,
        "answer": question.answer,
        "unit": question.unit,
        "tolerance": question.tolerance,
        "difficulty": question.difficulty if question.difficulty is not None else 1,
        "tags": question.tags,
        "hint": question.hint,
        "explanation": question.explanation,
    }
    new_hash = compute_hash(fields)

    by_external_id = None
    if question.id:
        row = get_question_by_external_id(ctx.connection, question.id)
        if row is not None:
            by_external_id = (row["id"], row["content_hash"])

    by_hash_in_room = None
    if room_id is not None:
        row = get_question_by_room_and_hash(ctx.connection, room_id, new_hash)
        if row is not None:
            by_hash_in_room = (row["id"], row["content_hash"])

    action, existing_id = match_content(new_hash, by_external_id, by_hash_in_room)
    fields["content_hash"] = new_hash
    return PlannedQuestion(position_path=position_path, action=action, existing_id=existing_id, fields=fields)


def build_card_plan(ctx: BuildContext, card: CardBlock, room_id: int | None, position_path: str) -> PlannedCard:
    """Normalisiert eine geparste Karte zu DB-Feldern und matcht sie gegen bestehende Karten."""
    fields = {
        "external_id": card.id,
        "status": card.status or "active",
        "front": card.front,
        "back": card.back,
    }
    new_hash = compute_hash(fields)

    by_external_id = None
    if card.id:
        row = get_card_by_external_id(ctx.connection, card.id)
        if row is not None:
            by_external_id = (row["id"], row["content_hash"])

    by_hash_in_room = None
    if room_id is not None:
        row = get_card_by_room_and_hash(ctx.connection, room_id, new_hash)
        if row is not None:
            by_hash_in_room = (row["id"], row["content_hash"])

    action, existing_id = match_content(new_hash, by_external_id, by_hash_in_room)
    fields["content_hash"] = new_hash
    return PlannedCard(position_path=position_path, action=action, existing_id=existing_id, fields=fields)
