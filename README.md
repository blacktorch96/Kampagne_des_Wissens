# Wissensmark

Persönliches RPG-Lerntool fürs eigene Studium: Markdown-Lernskripte werden zu einer Fantasy-Weltkarte mit Regionen, Gebieten und Dungeonräumen. Richtige Antworten in kurzen Lerneinheiten (Encounter, Kartenrast, Rechenrätsel, Fehlerpfad, Bosskampf) sichern Gebiete; falsche Antworten und Zeitablauf erhöhen den Gegnerdruck.

Kein Leaderboard, keine Coins — der sichtbare Lernfortschritt auf der Karte ist die Motivation.

## Stack

- Python 3.12+, Paketmanagement über [uv](https://docs.astral.sh/uv/)
- Flask (Web) + SQLite (`sqlite3` der Standardbibliothek, kein ORM)
- Jinja2-Templates, minimales CSS
- `rich` für CLI-Werkzeuge, `pytest` für Tests

## Schnellstart

```bash
uv sync                                                        # Abhängigkeiten installieren
uv run scripts/init_db.py                                      # Datenbank anlegen
uv run scripts/import_markdown.py docs/konzept/05_beispiel_markdown_import.md  # Beispiel importieren
uv run wissensmark.py                                          # Dev-Server starten
```

Die App läuft danach unter <http://127.0.0.1:5000> (Weltkarte unter `/`, Gebietsansicht unter `/gebiet/<id>`).

## Tests

```bash
uv run pytest
```

Die Spiellogik (`src/wissensmark/game/`) und der Markdown-Importer (`src/wissensmark/importer/`) sind vollständig ohne Flask/DB testbar.

## Projektstruktur

```text
src/wissensmark/
├── db/         Schema, Verbindungsaufbau, Repositories (SQLite)
├── importer/   Markdown-Parser und Import-Pipeline mit Matching
├── game/       Spielregeln als reine Python-Funktionen (Stabilität, Gegnerdruck,
│               Freischaltung, Lerneinheiten-Bewertung)
└── web/        Flask-App-Factory, Views, Templates
```

## Dokumentation

- Umsetzungsplan: [`tasks/wissensmark_umsetzungsplan_claude_code.md`](tasks/wissensmark_umsetzungsplan_claude_code.md)
- Konzept: [`docs/konzept/`](docs/konzept/)
- Aktueller Arbeitsstand: [`todo.md`](todo.md), [`CLAUDE.md`](CLAUDE.md)
- Entwicklungserkenntnisse: [`lessons.md`](lessons.md)
