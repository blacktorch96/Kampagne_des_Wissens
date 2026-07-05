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
P6 abgeschlossen: Einheiten-UI steht komplett (Encounter, Kartenrast,
Rechenrätsel, Fehlerpfad spielbar über echte Flask-Routen). Workflow-
Zustand (welche Fragen/Karten, Fortschritt) lebt in Flasks signierter
Session-Cookie; Historie und Endergebnis landen in unit_sessions/answers.
Alle vier Einheitentypen sind per curl UND pytest end-to-end gegen eine
spielbare Test-Fixture verifiziert (docs/konzept-Beispieldatei hat zu
wenige Fragen pro Raum, um Encounter real zu spielen - ROOM_MC_MIN=3).
`uv run pytest` läuft grün (181 Tests). Nachträglich (auf Nutzerwunsch):
bei falscher Antwort wird die richtige/erwartete Antwort mit angezeigt;
dabei einen echten Bug gefunden und behoben, bei dem das Feedback zur
allerletzten Frage/Karte eines Durchlaufs verschluckt wurde (siehe
lessons.md). `uv run pytest` läuft grün (184 Tests).

P7 abgeschlossen: Bosskampf und Gebietsabschluss. Boss-Fragenmix ist
gebietsweit (web/unit_selection.py::select_for_bosskampf,
game/units/bosskampf.py::build_boss_mix), Freischaltprüfung erscheint in
der Gebietsansicht mit Klartext-Begründung bei Sperre
(web/area_state.py::boss_lock_reasons). Statusübergänge sichern/befestigen/
meistern laufen über einen neuen Orchestrierungs-Layer
(web/unit_status_progress.py::next_main_status, ruft die reinen
P3-Funktionen aus game/area_status.py mit echten DB-Zuständen auf).
Bosskampf-Ergebnis (Triumph/Rückschlag/Zurückgedrängt) zeigt
kategorienspezifischen Fließtext auf der Ergebnisseite. Dabei einen
Widerspruch im Umsetzungsplan selbst gefunden: die P7-DoD nennt "Scheitern
mit 6/10 setzt active_pressure auf 3", was der eigenen, in P4 bereits
getesteten Boss-Ergebnistabelle widerspricht (6/10=60% ist "Rückschlag"
mit +1, nicht "Zurückgedrängt" mit =3; siehe lessons.md). Neue
Test-Fixture tests/web/conftest.py::BOSS_READY_MARKDOWN/boss_client
(3 Räume à 4 MC-Fragen) für einen echten Bosskampf-Durchstich nötig, da
die P6-Fixture zu klein für AREA_BOSS_POOL_MIN=10 war. Zusätzlich mit
echtem Flask-Dev-Server + curl gegen die Konzept-Beispieldatei verifiziert
(Boss dort korrekt gesperrt mit allen drei zutreffenden Gründen angezeigt).
`uv run pytest` läuft grün (190 Tests).

P8 abgeschlossen: Startseite, Empfehlung, Rückkehrer-Quest. **Das MVP ist
damit vollständig** (Umsetzungsplan Abschnitt 6: "Ende des MVP nach P8").
Startseite (Begrüßung, aktuelles Ziel, empfohlene Aktion mit Grund,
Weltstatus, Rückkehrer-Quest-Banner) wird als Block oberhalb der
bestehenden Weltkarte auf derselben "/"-Route gerendert, keine eigene
Route (siehe lessons.md). Neu: game/recommender.py::find_current_area
(Auswahl-Heuristik fürs "aktuelle Ziel"), web/start_state.py (reine
Aggregation, keine DB-Zugriffe). Der Rückkehrer-Quest-"Ablauf" brauchte
keinen neuen Engine-Code - last_success_at (P6) und live berechneter
decay_pressure (P3) lösen den Zeitdruck-Reset bereits automatisch aus,
P8 musste nur noch die Banner-Anzeige verdrahten. `uv run pytest` läuft
grün (199 Tests).

Nachträgliche Korrektur (Nutzer hat beim eigenen Testen bemerkt): Boss-
Freischaltung verlangte nur BOSS_UNLOCK_ROOMS (3) abgeschlossene Räume,
nicht ALLE Räume des Gebiets - bei mehr als 3 Räumen ließ sich der Boss
dadurch vorzeitig freischalten. game/unlocking.py::boss_unlocked verlangt
jetzt completed_rooms >= total_rooms (mit total_rooms >= BOSS_UNLOCK_ROOMS
als Mindestgröße). total_rooms wird jetzt durch build_area_state und alle
vier Aufrufstellen durchgereicht (siehe lessons.md P7-Nachtrag).
`uv run pytest` läuft grün (201 Tests).

P9 abgeschlossen (Post-MVP): Fragengenerierung per Claude. Prompt-Vorlage
liegt jetzt unter docs/prompts/fragengenerierung.md (per git mv umbenannt,
lag vorher unter anderem Dateinamen bereits vor). Neue Review-Ansicht
(web/views_review.py, Route /review, Nav-Link im Header): Liste aller
draft-/needs_review-Fragen mit Gebiets-/Raumkontext, Aktionen active/
needs_review/disabled (nur Fragen, keine Karten - der Plan spricht nur
von "draft-Fragen", cards.status hat auch kein draft-Default). Import-
warnungen bei zu kleinem Fragenpool verlinken jetzt die Prompt-Vorlage als
nächsten Schritt (validator.py). `uv run pytest` läuft grün (208 Tests).
Damit ist der komplette Umsetzungsplan (P0-P9) abgearbeitet.

Zusätzlich (außerhalb der P-Reihenfolge, auf Nutzerwunsch): Root-Entry-Points
`wissensmark.py` (uv run wissensmark.py [import DATEI.md]) und `wsgi.py`
(für `uv run flask import DATEI.md`) angelegt. Beide entfernen ihr eigenes
Verzeichnis aus sys.path, sonst verdeckt die gleichnamige Datei das
installierte wissensmark-Package (siehe lessons.md - Vorsicht: derselbe
Effekt tritt auch bei `uv run python -c "..."` aus dem Projekt-Root auf,
wenn dabei `wissensmark.*` importiert wird). Datenbank wird jetzt bei
jedem App-Start automatisch angelegt (db/bootstrap.py::ensure_database,
in create_app() verdrahtet).
