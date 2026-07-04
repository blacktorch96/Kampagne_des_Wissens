"""Datenobjekte für die aus Markdown extrahierten game-/question-/card-Blöcke."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class GameBlock:
    """Optionaler Spielmetadaten-Block für Gebiete (type: area) oder Räume (type: room)."""

    block_type: str | None
    fields: dict[str, str]


@dataclass
class QuestionBlock:
    """Eine question-Block-Definition (multiple_choice oder calculation)."""

    qtype: str | None
    id: str | None
    status: str | None
    difficulty: int | None
    question: str | None
    options: dict[str, str] | None
    answer: str | None
    unit: str | None
    tolerance: float | None
    tags: str | None
    hint: str | None
    explanation: str | None


@dataclass
class CardBlock:
    """Ein card-Block (Karteikarte, nicht automatisch bewertbar)."""

    id: str | None
    status: str | None
    front: str | None
    back: str | None


@dataclass
class BlockExtractionResult:
    """Ergebnis der Blockextraktion aus einem Markdown-Abschnitt."""

    game_block: GameBlock | None
    questions: list[QuestionBlock]
    cards: list[CardBlock]
    lerntext_lines: list[str]
