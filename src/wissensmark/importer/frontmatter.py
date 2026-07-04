"""Liest Markdown-Dateien ein und löst optionale YAML-Kopfdaten (Frontmatter) heraus."""

from __future__ import annotations

from pathlib import Path


def read_markdown_text(path: Path) -> str:
    """Liest eine Markdown-Datei UTF-8-codiert; Zeilenenden werden dabei normalisiert."""
    return path.read_text(encoding="utf-8")


def extract_frontmatter(text: str) -> tuple[dict[str, str], str]:
    """Löst optionale Kopfdaten (--- ... ---) am Dateianfang heraus.

    Gibt ein leeres dict zurück, wenn keine oder keine geschlossene
    Frontmatter-Umrandung gefunden wird; der gesamte Text bleibt dann Body.
    """
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return {}, text
    for index in range(1, len(lines)):
        if lines[index].strip() == "---":
            frontmatter = _parse_key_value_lines(lines[1:index])
            remainder = "\n".join(lines[index + 1 :])
            return frontmatter, remainder
    return {}, text


def _parse_key_value_lines(lines: list[str]) -> dict[str, str]:
    """Parst einfache `key: value`-Zeilen, getrennt am ersten Doppelpunkt."""
    result: dict[str, str] = {}
    for raw_line in lines:
        if not raw_line.strip() or ":" not in raw_line:
            continue
        key, _, value = raw_line.partition(":")
        result[key.strip()] = value.strip()
    return result
