"""Rich-Ausgabe der Import-Vorschau (ImportPlan) für scripts/import_markdown.py."""

from __future__ import annotations

from rich.console import Console
from rich.table import Table

from wissensmark.importer.import_types import ImportPlan

ACTION_STYLES = {"new": "green", "updated": "yellow", "unchanged": "dim"}


def render_plan(console: Console, plan: ImportPlan) -> None:
    """Rendert die komplette Import-Vorschau als rich-Tabellen auf der Konsole."""
    _render_structure_table(console, plan)
    _render_content_table(console, plan)
    _render_warnings_table(console, plan)
    _render_summary(console, plan)


def _render_structure_table(console: Console, plan: ImportPlan) -> None:
    """Zeigt Region/Gebiete/Räume mit ihrer geplanten Aktion."""
    table = Table(title="Struktur")
    table.add_column("Position")
    table.add_column("Typ")
    table.add_column("Titel")
    table.add_column("Aktion")

    region = plan.region
    table.add_row("1", "Region", region.title, _styled(region.action))
    for area in region.areas:
        table.add_row(area.position_path, "Gebiet", area.title, _styled(area.action))
        for room in area.rooms:
            table.add_row(room.position_path, "Raum", room.title, _styled(room.action))
    console.print(table)


def _render_content_table(console: Console, plan: ImportPlan) -> None:
    """Zeigt Fragen und Karten mit ihrer geplanten Aktion."""
    table = Table(title="Fragen und Karten")
    table.add_column("Position")
    table.add_column("Typ")
    table.add_column("Inhalt")
    table.add_column("Aktion")

    for area in plan.region.areas:
        for room in area.rooms:
            for question in room.questions:
                content = _truncate(question.fields.get("question"))
                table.add_row(question.position_path, "Frage", content, _styled(question.action))
            for card in room.cards:
                table.add_row(card.position_path, "Karte", _truncate(card.fields.get("front")), _styled(card.action))
    console.print(table)


def _render_warnings_table(console: Console, plan: ImportPlan) -> None:
    """Zeigt Validierungswarnungen/-fehler, falls vorhanden."""
    if not plan.warnings:
        return
    table = Table(title="Warnungen")
    table.add_column("Stufe")
    table.add_column("Position")
    table.add_column("Meldung")
    for warning in plan.warnings:
        style = "red" if warning.level == "error" else "yellow"
        table.add_row(f"[{style}]{warning.level}[/{style}]", warning.position_path, warning.message)
    console.print(table)


def _render_summary(console: Console, plan: ImportPlan) -> None:
    """Zeigt eine kurze Zusammenfassung der archivierten Objekte."""
    archived_total = (
        len(plan.archived_area_ids)
        + len(plan.archived_room_ids)
        + len(plan.archived_question_ids)
        + len(plan.archived_card_ids)
    )
    if archived_total:
        console.print(f"[red]{archived_total} Objekt(e) werden archiviert.[/red]")


def _styled(action: str) -> str:
    """Formatiert eine Aktion mit rich-Markup-Farbe."""
    style = ACTION_STYLES.get(action, "")
    return f"[{style}]{action}[/{style}]" if style else action


def _truncate(text: str | None, limit: int = 60) -> str:
    """Kürzt langen Text für die Tabellenanzeige."""
    if not text:
        return ""
    return text if len(text) <= limit else text[: limit - 1] + "…"
