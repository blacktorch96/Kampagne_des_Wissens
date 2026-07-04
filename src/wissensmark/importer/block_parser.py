"""Extrahiert game-, question- und card-Codezäune aus einem Markdown-Abschnitt.

Andere Codezäune (z. B. ```text oder ```python im Lerntext) sind opak: Sie
werden überlesen und unverändert an den Lerntext zurückgegeben, ohne die
Erkennung nachfolgender Blöcke zu stören.
"""

from __future__ import annotations

from wissensmark.importer.block_builders import (
    build_card_block,
    build_game_block,
    build_question_block,
)
from wissensmark.importer.blocks import BlockExtractionResult, GameBlock


def extract_blocks(body_lines: list[str]) -> BlockExtractionResult:
    """Durchsucht die Zeilen eines Abschnitts nach game-/question-/card-Codezäunen."""
    game_block: GameBlock | None = None
    questions = []
    cards = []
    lerntext_lines: list[str] = []

    index = 0
    while index < len(body_lines):
        line = body_lines[index]
        info = _fence_info(line)
        if info is None:
            lerntext_lines.append(line)
            index += 1
            continue

        inner_lines, index = _collect_fence_body(body_lines, index + 1)
        if info == "game":
            game_block = build_game_block(inner_lines)
        elif info == "question":
            questions.append(build_question_block(inner_lines))
        elif info == "card":
            cards.append(build_card_block(inner_lines))
        else:
            lerntext_lines.append(line)
            lerntext_lines.extend(inner_lines)
            lerntext_lines.append("```")

    return BlockExtractionResult(
        game_block=game_block,
        questions=questions,
        cards=cards,
        lerntext_lines=lerntext_lines,
    )


def _fence_info(line: str) -> str | None:
    """Gibt den Info-String einer öffnenden Codezaun-Zeile zurück, sonst None."""
    stripped = line.strip()
    return stripped[3:].strip() if stripped.startswith("```") else None


def _collect_fence_body(lines: list[str], start: int) -> tuple[list[str], int]:
    """Sammelt Zeilen bis zum schließenden Codezaun, gibt sie plus Folgeindex zurück."""
    inner: list[str] = []
    index = start
    while index < len(lines) and lines[index].strip() != "```":
        inner.append(lines[index])
        index += 1
    return inner, index + 1
