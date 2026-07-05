"""Import-Pipeline: Vorschau bauen (build_plan) und nach Bestätigung übernehmen (apply_plan).

Reimport derselben, unveränderten Datei erzeugt eine leere Übernahme
(alle Aktionen 'unchanged', keine archivierten IDs) - siehe P2-DoD in todo.md.
"""

from __future__ import annotations

import sqlite3
from pathlib import Path

from wissensmark.clock import Clock
from wissensmark.importer.frontmatter import read_markdown_text
from wissensmark.importer.import_types import ImportPlan
from wissensmark.importer.pipeline_apply import apply_plan
from wissensmark.importer.pipeline_build import build_plan


def preview_file(connection: sqlite3.Connection, path: Path) -> ImportPlan:
    """Liest eine Markdown-Datei ein und baut die Import-Vorschau (kein Schreibzugriff)."""
    text = read_markdown_text(path)
    return build_plan(connection, text, source_file=str(path))


def import_file(connection: sqlite3.Connection, path: Path, clock: Clock) -> ImportPlan:
    """Baut die Vorschau und übernimmt sie sofort (für nicht-interaktive Nutzung/Tests)."""
    plan = preview_file(connection, path)
    apply_plan(connection, plan, clock)
    return plan
