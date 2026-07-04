"""Baut GameBlock/QuestionBlock/CardBlock aus geparsten key:value-Feldern.

Fehlende Pflichtfelder führen bewusst nicht zu Fehlern: Das Parsen bleibt rein
strukturell (P1), die inhaltliche Prüfung übernimmt validator.py (P2).
"""

from __future__ import annotations

from wissensmark.importer.blocks import CardBlock, GameBlock, QuestionBlock
from wissensmark.importer.kv_block import parse_kv_block


def build_game_block(lines: list[str]) -> GameBlock:
    """Baut einen GameBlock aus den geparsten Zeilen."""
    fields = _as_str_dict(parse_kv_block(lines))
    block_type = fields.pop("type", None)
    return GameBlock(block_type=block_type, fields=fields)


def build_question_block(lines: list[str]) -> QuestionBlock:
    """Baut einen QuestionBlock aus den geparsten Zeilen; fehlende Felder werden None."""
    fields = parse_kv_block(lines)
    options = fields.get("options")
    difficulty = fields.get("difficulty")
    return QuestionBlock(
        qtype=_as_str(fields.get("type")),
        id=_as_str(fields.get("id")),
        status=_as_str(fields.get("status")),
        difficulty=int(difficulty) if isinstance(difficulty, str) else None,
        question=_as_str(fields.get("question")),
        options=options if isinstance(options, dict) else None,
        answer=_as_str(fields.get("answer")),
        unit=_as_str(fields.get("unit")),
        tolerance=_parse_tolerance(fields.get("tolerance")),
        tags=_as_str(fields.get("tags")),
        hint=_as_str(fields.get("hint")),
        explanation=_as_str(fields.get("explanation")),
    )


def build_card_block(lines: list[str]) -> CardBlock:
    """Baut einen CardBlock aus den geparsten Zeilen; fehlende Felder werden None."""
    fields = _as_str_dict(parse_kv_block(lines))
    return CardBlock(
        id=fields.get("id"),
        status=fields.get("status"),
        front=fields.get("front"),
        back=fields.get("back"),
    )


def _as_str(value: str | dict[str, str] | None) -> str | None:
    """Gibt den Wert nur zurück, wenn er ein einfacher String ist."""
    return value if isinstance(value, str) else None


def _as_str_dict(fields: dict[str, str | dict[str, str]]) -> dict[str, str]:
    """Filtert ein geparstes Mapping auf reine String-Werte (verschachtelte verwerfen)."""
    return {key: value for key, value in fields.items() if isinstance(value, str)}


def _parse_tolerance(value: str | dict[str, str] | None) -> float | None:
    """Parst die Toleranz als float, akzeptiert Komma als Dezimaltrennzeichen."""
    if not isinstance(value, str):
        return None
    return float(value.replace(",", "."))
