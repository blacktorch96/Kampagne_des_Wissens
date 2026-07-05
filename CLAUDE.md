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
P0 bis P4 abgeschlossen. P4: Lerneinheiten-Engine steht (game/grading.py,
selection.py, units/{base,encounter,kartenrast,rechenraetsel,fehlerpfad,
bosskampf}.py, recommender.py). Wichtige Abweichung: Der Bosskampf-Fragenmix
folgt rules_config.py (bis zu 3 Fehlerfragen, bis zu 2 Rechenaufgaben, Rest
MC), nicht der älteren 70/20/10-Prozentangabe mit Kartenanteil aus
07_lerneinheiten.md — der Umsetzungsplan ist bei Widersprüchen verbindlich
(siehe lessons.md). `uv run pytest` läuft grün (164 Tests).
Nächster Schritt: P5 – Flask-Grundgerüst, Weltkarte, Gebietsansicht
(web/__init__.py App-Factory, views_map.py, views_area.py, Templates).
