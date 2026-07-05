"""Sammelt Warnungen und Archivierungs-IDs während des Vorschau-Aufbaus (pipeline_build*.py)."""

from __future__ import annotations

import sqlite3
from dataclasses import dataclass, field

from wissensmark.importer.import_types import ImportWarning


@dataclass
class BuildContext:
    """Laufender Sammelzustand beim Aufbau der Import-Vorschau (nur Lesezugriffe auf die DB)."""

    connection: sqlite3.Connection
    warnings: list[ImportWarning] = field(default_factory=list)
    archived_area_ids: list[int] = field(default_factory=list)
    archived_room_ids: list[int] = field(default_factory=list)
    archived_question_ids: list[int] = field(default_factory=list)
    archived_card_ids: list[int] = field(default_factory=list)
