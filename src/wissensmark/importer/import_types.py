"""Datenstrukturen für den Import-Plan (Vorschau) und dessen Übernahme in die DB."""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class ImportWarning:
    """Ein Validierungsbefund: Pflichtfeld fehlt oder Poolgröße unterschritten."""

    level: str
    message: str
    position_path: str


@dataclass
class PlannedQuestion:
    """Geplante Frage: Aktion (new/updated/unchanged) plus die zu schreibenden Felder."""

    position_path: str
    action: str
    existing_id: int | None
    fields: dict


@dataclass
class PlannedCard:
    """Geplante Karte: Aktion (new/updated/unchanged) plus die zu schreibenden Felder."""

    position_path: str
    action: str
    existing_id: int | None
    fields: dict


@dataclass
class PlannedRoom:
    """Geplanter Raum inklusive seiner Fragen und Karten."""

    position_path: str
    order_index: int
    title: str
    action: str
    existing_id: int | None
    game_fields: dict
    questions: list[PlannedQuestion] = field(default_factory=list)
    cards: list[PlannedCard] = field(default_factory=list)


@dataclass
class PlannedArea:
    """Geplantes Gebiet inklusive seiner Räume."""

    position_path: str
    order_index: int
    title: str
    action: str
    existing_id: int | None
    game_fields: dict
    rooms: list[PlannedRoom] = field(default_factory=list)


@dataclass
class PlannedRegion:
    """Geplante Region inklusive ihrer Gebiete."""

    title: str
    action: str
    existing_id: int | None
    frontmatter: dict
    areas: list[PlannedArea] = field(default_factory=list)


@dataclass
class ImportPlan:
    """Vollständige Vorschau eines Imports: was passiert, welche Warnungen gibt es."""

    source_file: str
    region: PlannedRegion
    warnings: list[ImportWarning] = field(default_factory=list)
    archived_area_ids: list[int] = field(default_factory=list)
    archived_room_ids: list[int] = field(default_factory=list)
    archived_question_ids: list[int] = field(default_factory=list)
    archived_card_ids: list[int] = field(default_factory=list)
