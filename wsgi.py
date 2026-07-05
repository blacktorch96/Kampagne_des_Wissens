"""WSGI-Einstiegspunkt: erlaubt Flask-CLI-Autodetektion (z. B. `uv run flask import ...`).

Für den Dev-Server im Alltag: uv run wissensmark.py
"""

import sys
from pathlib import Path

# Sonst würde Python das Skript wissensmark.py im Projekt-Root als
# "wissensmark"-Modul auflösen (Flask fügt das Arbeitsverzeichnis zu sys.path
# hinzu) statt das echte, unter src/ installierte Package zu finden.
sys.path = [p for p in sys.path if Path(p).resolve() != Path(__file__).resolve().parent]

from wissensmark.web import create_app  # noqa: E402

app = create_app()
