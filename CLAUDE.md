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
P0, P1 und P2 abgeschlossen. P2: Import-Pipeline steht komplett
(importer/matcher.py, validator.py, pipeline.py + pipeline_build*.py +
pipeline_apply.py, report.py, scripts/import_markdown.py, dazu
db/repo_structure.py/repo_areas.py/repo_rooms.py/repo_questions.py/
repo_cards.py/repo_common.py). Wichtige Design-Entscheidung: Gebiete/Räume
matchen nur über Position (order_index), nicht über Hash+Position wie
Fragen/Karten — sonst würden Tippfehlerkorrekturen den Spielfortschritt
zerstören (mit Nutzer abgestimmt, siehe lessons.md). content_mapping-Tabelle
aus dem P0-Schema wird bewusst nicht genutzt. `uv run pytest` läuft grün
(59 Tests). Alle drei P2-DoD-Szenarien (ID-Update, Archivierung, Idempotenz)
sind sowohl end-to-end manuell als auch als pytest verifiziert.
Nächster Schritt: P3 – Engine-Kern: Stabilität, Druck, Freischaltung
(game/stability.py, pressure.py, unlocking.py, area_status.py).
