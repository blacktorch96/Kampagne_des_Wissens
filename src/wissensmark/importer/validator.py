"""Prüft Pflichtfelder (03_markdown_standard.md) und Poolgrößen (rules_config.py)."""

from __future__ import annotations

from wissensmark.game.rules_config import (
    AREA_BOSS_POOL_MIN,
    AREA_BOSS_POOL_RECOMMENDED,
    ROOM_MC_MIN,
    ROOM_MC_RECOMMENDED,
)
from wissensmark.importer.blocks import CardBlock, QuestionBlock
from wissensmark.importer.import_types import ImportWarning

KNOWN_QUESTION_TYPES = {"multiple_choice", "calculation"}


def validate_question(question: QuestionBlock, position_path: str) -> list[ImportWarning]:
    """Prüft die Pflichtfelder einer Frage abhängig von ihrem Typ."""
    if question.qtype not in KNOWN_QUESTION_TYPES:
        return [ImportWarning("error", f"Unbekannter oder fehlender Fragetyp: {question.qtype!r}", position_path)]

    warnings = []
    if not question.question:
        warnings.append(ImportWarning("error", "Pflichtfeld 'question' fehlt", position_path))
    if not question.answer:
        warnings.append(ImportWarning("error", "Pflichtfeld 'answer' fehlt", position_path))
    if question.qtype == "multiple_choice" and not question.options:
        warnings.append(ImportWarning("error", "Pflichtfeld 'options' fehlt (multiple_choice)", position_path))
    return warnings


def validate_card(card: CardBlock, position_path: str) -> list[ImportWarning]:
    """Prüft die Pflichtfelder einer Karteikarte."""
    warnings = []
    if not card.front:
        warnings.append(ImportWarning("error", "Pflichtfeld 'front' fehlt", position_path))
    if not card.back:
        warnings.append(ImportWarning("error", "Pflichtfeld 'back' fehlt", position_path))
    return warnings


_GENERATION_HINT = "Vorlage zur Fragengenerierung: docs/prompts/fragengenerierung.md."
_REVIEW_HINT = "Freigabe in der Review-Ansicht (/review) oder per status: active im Markdown."


def validate_room_mc_pool(
    active_mc_count: int, room_title: str, position_path: str, draft_mc_count: int = 0
) -> ImportWarning | None:
    """Warnt, wenn ein Raum zu wenige MC-Fragen für einen Encounter hat.

    Reichen die aktiven Fragen nicht, liegen aber genug Entwürfe vor, ist die
    Freigabe der nächste Schritt - nicht das Generieren weiterer Fragen.
    """
    if active_mc_count >= ROOM_MC_RECOMMENDED:
        return None
    if active_mc_count < ROOM_MC_MIN and active_mc_count + draft_mc_count >= ROOM_MC_MIN:
        return ImportWarning(
            "info",
            f"Raum '{room_title}': {draft_mc_count} MC-Fragen im Entwurf, {active_mc_count} aktiv - "
            f"Encounter verfügbar, sobald mindestens {ROOM_MC_MIN} freigegeben sind. {_REVIEW_HINT}",
            position_path,
        )
    if active_mc_count < ROOM_MC_MIN:
        return ImportWarning(
            "warning",
            f"Raum '{room_title}': nur {active_mc_count} aktive MC-Fragen "
            f"(< {ROOM_MC_MIN}) - Encounter nicht verfügbar. {_GENERATION_HINT}",
            position_path,
        )
    return ImportWarning(
        "warning",
        f"Raum '{room_title}': {active_mc_count} aktive MC-Fragen "
        f"(empfohlen: {ROOM_MC_RECOMMENDED}). {_GENERATION_HINT}",
        position_path,
    )


def validate_area_boss_pool(
    active_pool_count: int, area_title: str, position_path: str, draft_pool_count: int = 0
) -> ImportWarning | None:
    """Warnt, wenn ein Gebiet zu wenige Fragen für einen Bosskampf-Pool hat (analog zum Raum-Pool)."""
    if active_pool_count >= AREA_BOSS_POOL_RECOMMENDED:
        return None
    if active_pool_count < AREA_BOSS_POOL_MIN and active_pool_count + draft_pool_count >= AREA_BOSS_POOL_MIN:
        return ImportWarning(
            "info",
            f"Gebiet '{area_title}': {draft_pool_count} Fragen im Entwurf, {active_pool_count} aktiv - "
            f"Boss freischaltbar, sobald mindestens {AREA_BOSS_POOL_MIN} freigegeben sind. {_REVIEW_HINT}",
            position_path,
        )
    if active_pool_count < AREA_BOSS_POOL_MIN:
        return ImportWarning(
            "warning",
            f"Gebiet '{area_title}': nur {active_pool_count} aktive Fragen "
            f"(< {AREA_BOSS_POOL_MIN}) - Boss nicht freischaltbar. {_GENERATION_HINT}",
            position_path,
        )
    return ImportWarning(
        "warning",
        f"Gebiet '{area_title}': {active_pool_count} aktive Fragen "
        f"(empfohlen: {AREA_BOSS_POOL_RECOMMENDED}). {_GENERATION_HINT}",
        position_path,
    )
