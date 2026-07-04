"""Lenienter key:value-Parser für den Inhalt von game-/question-/card-Codezäunen.

Bewusst kein YAML-Parser: YAML verbietet unquotierte Werte, die selbst ein
"`: `" enthalten (z. B. Options-Texte mit Doppelpunkt). Hier wird pro Zeile nur
am ersten Doppelpunkt getrennt, das macht solche Werte unproblematisch.
"""

from __future__ import annotations


def parse_kv_block(lines: list[str]) -> dict[str, str | dict[str, str]]:
    """Parst Block-Inhalt als flache key:value-Paare mit optionalem eingerücktem Mapping.

    Eine Zeile ohne Wert hinter dem Doppelpunkt (z. B. "options:") öffnet ein
    verschachteltes Mapping aus den nachfolgenden eingerückten Zeilen.
    """
    result: dict[str, str | dict[str, str]] = {}
    index = 0
    while index < len(lines):
        line = lines[index]
        if not line.strip() or line[:1].isspace():
            index += 1
            continue

        key, _, value = line.partition(":")
        key = key.strip()
        value = value.strip()
        if value:
            result[key] = value
            index += 1
            continue

        nested, index = _parse_nested_mapping(lines, index + 1)
        result[key] = nested
    return result


def _parse_nested_mapping(lines: list[str], start: int) -> tuple[dict[str, str], int]:
    """Liest eingerückte `key: value`-Zeilen ab start, bis Einrückung endet."""
    nested: dict[str, str] = {}
    index = start
    while index < len(lines) and lines[index].strip() and lines[index][:1].isspace():
        nested_key, _, nested_value = lines[index].strip().partition(":")
        nested[nested_key.strip()] = nested_value.strip()
        index += 1
    return nested, index
