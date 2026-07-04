"""Zentrale Pfad- und Konfigurationswerte, überschreibbar über Umgebungsvariablen."""

import os
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent
DATA_DIR = Path(os.environ.get("WISSENSMARK_DATA_DIR", PROJECT_ROOT / "data"))
DB_PATH = Path(os.environ.get("WISSENSMARK_DB_PATH", DATA_DIR / "wissensmark.sqlite"))
MARKDOWN_DIR = Path(os.environ.get("WISSENSMARK_MARKDOWN_DIR", DATA_DIR / "markdown"))
