"""Entry point für die lokale Entwicklung.

Aufrufe:
  uv run wissensmark.py                  Startet den Dev-Server
  uv run wissensmark.py import DATEI.md  Importiert eine Markdown-Datei

Die Datenbank wird bei Bedarf automatisch mit aktuellem Schema angelegt.
"""

import sys
from pathlib import Path

# Ohne das würde Python dieses Skript selbst als "wissensmark"-Modul auflösen
# (gleicher Name, Skriptverzeichnis steht vor site-packages in sys.path) und
# "wissensmark.web" könnte nicht mehr gefunden werden.
sys.path = [p for p in sys.path if Path(p).resolve() != Path(__file__).resolve().parent]

from wissensmark.config import DB_PATH  # noqa: E402
from wissensmark.db.bootstrap import ensure_database  # noqa: E402
from wissensmark.importer.cli import run_import  # noqa: E402
from wissensmark.web import create_app  # noqa: E402


def main() -> None:
    """Wertet die Kommandozeile aus: Import-Kommando oder Dev-Server-Start."""
    ensure_database(DB_PATH)

    if len(sys.argv) > 1 and sys.argv[1] == "import":
        if len(sys.argv) != 3:
            print("Nutzung: uv run wissensmark.py import <pfad-zur-markdown-datei>")
            sys.exit(1)
        run_import(Path(sys.argv[2]), DB_PATH)
        return

    create_app().run(debug=True)


if __name__ == "__main__":
    main()
