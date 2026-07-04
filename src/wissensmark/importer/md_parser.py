"""Parst die Markdown-Grundstruktur: Region/Gebiet/Raum-Hierarchie aus Überschriften.

Codezäune (```) werden beim Erkennen von Überschriften übersprungen, damit
Beispieltext mit `#`-Zeichen innerhalb eines Blocks keine falschen Überschriften
erzeugt. Frontmatter wird in frontmatter.py gelöst, game-/question-/card-Blöcke
in block_parser.py.
"""

from __future__ import annotations

from dataclasses import dataclass, field

from wissensmark.importer.frontmatter import extract_frontmatter


@dataclass
class RoomNode:
    """Ein Raum (H3), mit den rohen Zeilen seines Abschnitts."""

    title: str
    body_lines: list[str] = field(default_factory=list)


@dataclass
class AreaNode:
    """Ein Gebiet (H2) mit seinen Räumen."""

    title: str
    body_lines: list[str] = field(default_factory=list)
    rooms: list[RoomNode] = field(default_factory=list)


@dataclass
class RegionNode:
    """Eine Region (H1) mit ihren Gebieten."""

    title: str
    body_lines: list[str] = field(default_factory=list)
    areas: list[AreaNode] = field(default_factory=list)


@dataclass
class ParsedDocument:
    """Ergebnis des Strukturparsings: Frontmatter plus Region-Baum."""

    frontmatter: dict[str, str]
    regions: list[RegionNode]


def parse_markdown(text: str) -> ParsedDocument:
    """Zerlegt Markdown-Text in Frontmatter plus Region/Gebiet/Raum-Baum."""
    frontmatter, remainder = extract_frontmatter(text)
    regions = _parse_headings(remainder.splitlines())
    return ParsedDocument(frontmatter=frontmatter, regions=regions)


def _fence_info(line: str) -> str | None:
    """Gibt den Info-String einer öffnenden Codezaun-Zeile zurück, sonst None."""
    stripped = line.strip()
    return stripped[3:].strip() if stripped.startswith("```") else None


def _is_fence_end(line: str) -> bool:
    """Prüft, ob eine Zeile ein schließender, bare Codezaun ist."""
    return line.strip() == "```"


def _heading_level(line: str) -> tuple[int, str] | None:
    """Erkennt H1/H2/H3-Überschriften (# / ## / ###) außerhalb von Codezäunen."""
    stripped = line.strip()
    for level, prefix in ((3, "### "), (2, "## "), (1, "# ")):
        if stripped.startswith(prefix):
            return level, stripped[len(prefix) :].strip()
    return None


def _parse_headings(lines: list[str]) -> list[RegionNode]:
    """Baut den Region/Gebiet/Raum-Baum; Codezaun-Inhalte bleiben unangetastet."""
    regions: list[RegionNode] = []
    current_region: RegionNode | None = None
    current_area: AreaNode | None = None
    current_room: RoomNode | None = None
    inside_fence = False

    def target() -> list[str]:
        if current_room is not None:
            return current_room.body_lines
        if current_area is not None:
            return current_area.body_lines
        if current_region is not None:
            return current_region.body_lines
        return []

    for line in lines:
        if inside_fence:
            target().append(line)
            inside_fence = not _is_fence_end(line)
            continue

        if _fence_info(line) is not None:
            inside_fence = True
            target().append(line)
            continue

        heading = _heading_level(line)
        if heading is None:
            target().append(line)
            continue

        level, title = heading
        if level == 1:
            current_region = RegionNode(title=title)
            regions.append(current_region)
            current_area = None
            current_room = None
        elif level == 2:
            if current_region is None:
                current_region = RegionNode(title="")
                regions.append(current_region)
            current_area = AreaNode(title=title)
            current_region.areas.append(current_area)
            current_room = None
        else:
            if current_area is None:
                if current_region is None:
                    current_region = RegionNode(title="")
                    regions.append(current_region)
                current_area = AreaNode(title="")
                current_region.areas.append(current_area)
            current_room = RoomNode(title=title)
            current_area.rooms.append(current_room)

    return regions
