# Wissensmark

Persönliches RPG-Lerntool fürs eigene Studium: Markdown-Lernskripte werden zu einer Fantasy-Weltkarte mit Regionen, Gebieten und Dungeonräumen. Richtige Antworten in kurzen Lerneinheiten (Encounter, Kartenrast, Rechenrätsel, Fehlerpfad, Bosskampf) sichern Gebiete; falsche Antworten und Zeitablauf erhöhen den Gegnerdruck.

Kein Leaderboard, keine Coins — der sichtbare Lernfortschritt auf der Karte ist die Motivation.

**Status:** MVP vollständig (P0–P8 des Umsetzungsplans). Startseite mit Empfehlung
und Rückkehrer-Quest, Weltkarte, Gebietsansicht, alle fünf Lerneinheiten
(Encounter, Kartenrast, Rechenrätsel, Fehlerpfad, Bosskampf) und der komplette
Gebietsabschluss (sichern/befestigen/meistern) sind spielbar. Details siehe
[`todo.md`](todo.md) und [`CLAUDE.md`](CLAUDE.md).

## Stack

- Python 3.12+, Paketmanagement über [uv](https://docs.astral.sh/uv/)
- Flask (Web) + SQLite (`sqlite3` der Standardbibliothek, kein ORM)
- Jinja2-Templates, minimales CSS
- `rich` für CLI-Werkzeuge, `pytest` für Tests

## Schnellstart

```bash
uv sync                                                        # Abhängigkeiten installieren
uv run wissensmark.py import docs/konzept/05_beispiel_markdown_import.md  # Beispiel importieren
uv run wissensmark.py                                          # Dev-Server starten
```

Die Datenbank wird beim ersten Start automatisch mit aktuellem Schema angelegt
(`data/wissensmark.sqlite`, gitignored) — ein separater Init-Schritt ist nicht
nötig. Die App läuft danach unter <http://127.0.0.1:5000> (Startseite/Weltkarte
unter `/`, Gebietsansicht unter `/gebiet/<id>`).

Weitere eigene Markdown-Dateien lassen sich jederzeit nachimportieren, ohne
Bestehendes zu verlieren — Änderungen werden über IDs/Position erkannt,
entfernte Inhalte archiviert statt gelöscht (nie ein hartes Löschen).
Alternative Aufrufe für den Import:

```bash
uv run wissensmark.py import <pfad-zur-datei.md>   # ohne laufenden Server
uv run flask import <pfad-zur-datei.md>            # über wsgi.py/Flask-CLI
uv run scripts/import_markdown.py <pfad-zur-datei.md>  # Original-CLI-Skript
```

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
│               Freischaltung, Lerneinheiten-Bewertung, Empfehlung)
└── web/        Flask-App-Factory, Views, Templates (Startseite, Weltkarte,
                Gebietsansicht, Einheiten-UI, Bosskampf)
```

Root-Entry-Points: [`wissensmark.py`](wissensmark.py) (Dev-Server + Import-CLI)
und [`wsgi.py`](wsgi.py) (für `uv run flask import ...`).

## Dokumentation

- Umsetzungsplan: [`tasks/wissensmark_umsetzungsplan_claude_code.md`](tasks/wissensmark_umsetzungsplan_claude_code.md)
- Konzept: [`docs/konzept/`](docs/konzept/)
- Aktueller Arbeitsstand: [`todo.md`](todo.md), [`CLAUDE.md`](CLAUDE.md)
- Entwicklungserkenntnisse: [`lessons.md`](lessons.md)
