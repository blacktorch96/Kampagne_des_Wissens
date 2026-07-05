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
P0 bis P5 abgeschlossen. P5: Flask-Grundgerüst steht (web/__init__.py
App-Factory mit injizierbarer Clock/DB-Pfad, views_map.py, views_area.py,
area_state.py, Templates + style.css im schlichten Dark-Academy-Stil).
Manuell mit echtem Flask-Dev-Server + curl verifiziert (kein Browser-Tool
in dieser Umgebung verfügbar, daher kein Screenshot). Beim Testen einen
echten Bug gefunden und behoben: die Weltkarte übergab an area_unlocked()
den Schleifenzähler statt area["order_index"] (siehe lessons.md).
`uv run pytest` läuft grün (170 Tests).
Nächster Schritt: P6 – Einheiten-UI (views_unit.py, Templates für Encounter/
Kartenrast/Rechenrätsel/Fehlerpfad, Session-Zustand in unit_sessions).

Zusätzlich (außerhalb der P-Reihenfolge, auf Nutzerwunsch): Root-Entry-Points
`wissensmark.py` (uv run wissensmark.py [import DATEI.md]) und `wsgi.py`
(für `uv run flask import DATEI.md`) angelegt. Beide entfernen ihr eigenes
Verzeichnis aus sys.path, sonst verdeckt die gleichnamige Datei das
installierte wissensmark-Package (siehe lessons.md). Datenbank wird jetzt
bei jedem App-Start automatisch angelegt (db/bootstrap.py::ensure_database,
in create_app() verdrahtet).
