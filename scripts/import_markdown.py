"""CLI-Werkzeug: Markdown-Datei importieren (Vorschau anzeigen, dann bestätigen)."""

import sys
from pathlib import Path

from wissensmark.config import DB_PATH
from wissensmark.importer.cli import run_import


def main() -> None:
    """Liest den Dateipfad von der Kommandozeile und startet den Import-Workflow."""
    if len(sys.argv) != 2:
        print("Nutzung: uv run scripts/import_markdown.py <pfad-zur-markdown-datei>")
        sys.exit(1)
    run_import(Path(sys.argv[1]), DB_PATH)


if __name__ == "__main__":
    main()
