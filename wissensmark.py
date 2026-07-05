"""Entry point für die lokale Entwicklung: startet den Flask-Dev-Server.

Aufruf: uv run wissensmark.py
Voraussetzung: Datenbank existiert bereits (uv run scripts/init_db.py).
"""

import sys
from pathlib import Path

# Ohne das würde Python dieses Skript selbst als "wissensmark"-Modul auflösen
# (gleicher Name, Skriptverzeichnis steht vor site-packages in sys.path) und
# "wissensmark.web" könnte nicht mehr gefunden werden.
sys.path = [p for p in sys.path if Path(p).resolve() != Path(__file__).resolve().parent]

from wissensmark.web import create_app  # noqa: E402

if __name__ == "__main__":
    create_app().run(debug=True)
