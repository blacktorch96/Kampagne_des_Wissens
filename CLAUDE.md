# Wissensmark – Projektkontext für Claude Code

## Projekt
Persönliches RPG-Lerntool „Wissensmark“ (Flask + SQLite).
Der Lerndachs bleibt Begleiterfigur im Spiel, ist aber nicht der
Produktname (Namenskonflikt mit anderem eigenen Tool). Konzept in docs/konzept/,
Umsetzungsplan in docs/umsetzungsplan.md. Der Umsetzungsplan ist
verbindlich; bei Widersprüchen zwischen Konzeptdateien gilt die
Beschlussfassung 2.0 bzw. der Umsetzungsplan.

## Konventionen
- Python 3.12+, uv für alles (uv run, uv add), niemals pip direkt
- Max. 150 Zeilen pro .py-Datei; bei Überschreitung Modul aufteilen
- Docstrings für alle Funktionen und Methoden
- Engine-Code (src/wissensmark/game/, importer/) importiert niemals
  Flask oder sqlite3
- Zeit nur über Clock-Injection (src/wissensmark/clock.py)
- Alle Spielregel-Konstanten ausschließlich in game/rules_config.py
- pathlib.Path statt String-Pfade; UTF-8 ohne BOM
- Entwicklung auf Windows, Betrieb auf Linux: keine OS-spezifischen
  Pfade oder Shell-Aufrufe

## Arbeitsweise
- Vor jeder Änderung: betroffene Tests identifizieren
- Nach jeder Änderung: uv run pytest
- Neue Spielregeln immer zuerst als Test aus der Konzepttabelle,
  dann Implementierung
- todo.md pflegen: erledigte Punkte abhaken, neue Erkenntnisse
  in lessons.md

## Aktueller Stand
P0 und P1 abgeschlossen. P1: Markdown-Struktur- und Blockparsing steht
(importer/md_parser.py, frontmatter.py, block_parser.py, blocks.py,
block_builders.py, kv_block.py — bewusst kein YAML-Parser für Blockinhalte,
siehe lessons.md). `uv run pytest` läuft grün (32 Tests, davon 28 im
Importer, gegen docs/konzept/05_beispiel_markdown_import.md verifiziert).
Nächster Schritt: P2 – Import-Pipeline mit Matching (importer/matcher.py,
validator.py, pipeline.py, report.py, scripts/import_markdown.py).
