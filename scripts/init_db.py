"""CLI-Skript: legt die SQLite-Datenbank mit vollständigem Schema an."""

from rich.console import Console

from wissensmark.config import DB_PATH
from wissensmark.db.connection import get_connection
from wissensmark.db.schema import create_schema, get_schema_version

console = Console()


def main() -> None:
    """Erstellt die Datenbankdatei (falls nötig) und legt das Schema an."""
    connection = get_connection(DB_PATH)
    create_schema(connection)
    version = get_schema_version(connection)
    connection.close()
    console.print(f"[green]Datenbank bereit:[/green] {DB_PATH} (Schemaversion {version})")


if __name__ == "__main__":
    main()
