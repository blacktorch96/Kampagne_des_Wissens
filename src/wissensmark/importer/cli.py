"""Gemeinsame Import-CLI-Logik: Vorschau anzeigen, Bestätigung abfragen, übernehmen.

Wird von drei Einstiegspunkten genutzt: scripts/import_markdown.py,
`uv run wissensmark.py import <datei>` und `uv run flask import <datei>`.
"""

from __future__ import annotations

import sys
from pathlib import Path

from rich.console import Console

from wissensmark.clock import SystemClock
from wissensmark.db.bootstrap import ensure_database
from wissensmark.db.connection import get_connection
from wissensmark.importer.pipeline import preview_file
from wissensmark.importer.pipeline_apply import apply_plan
from wissensmark.importer.report import render_plan


def run_import(path: Path, db_path: Path) -> None:
    """Zeigt die Import-Vorschau für path, fragt nach Bestätigung und übernimmt sie ggf."""
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    console = Console()

    ensure_database(db_path)
    connection = get_connection(db_path)
    plan = preview_file(connection, path)
    render_plan(console, plan)

    answer = console.input("Import übernehmen? [y/N] ").strip().lower()
    if answer == "y":
        apply_plan(connection, plan, SystemClock())
        console.print("[green]Import übernommen.[/green]")
    else:
        console.print("[yellow]Abgebrochen, keine Änderungen geschrieben.[/yellow]")
    connection.close()
