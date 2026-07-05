"""CLI-Werkzeug: Markdown-Datei importieren (Vorschau anzeigen, dann bestätigen)."""

import sys
from pathlib import Path

from rich.console import Console

from wissensmark.clock import SystemClock
from wissensmark.config import DB_PATH
from wissensmark.db.connection import get_connection
from wissensmark.importer.pipeline import preview_file
from wissensmark.importer.pipeline_apply import apply_plan
from wissensmark.importer.report import render_plan


def main() -> None:
    """Liest den Dateipfad von der Kommandozeile, zeigt die Vorschau und fragt nach Bestätigung."""
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    console = Console()

    if len(sys.argv) != 2:
        console.print("[red]Nutzung: uv run scripts/import_markdown.py <pfad-zur-markdown-datei>[/red]")
        sys.exit(1)

    path = Path(sys.argv[1])
    connection = get_connection(DB_PATH)
    plan = preview_file(connection, path)
    render_plan(console, plan)

    answer = console.input("Import übernehmen? [y/N] ").strip().lower()
    if answer == "y":
        apply_plan(connection, plan, SystemClock())
        console.print("[green]Import übernommen.[/green]")
    else:
        console.print("[yellow]Abgebrochen, keine Änderungen geschrieben.[/yellow]")
    connection.close()


if __name__ == "__main__":
    main()
