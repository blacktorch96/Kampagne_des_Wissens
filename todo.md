# Wissensmark – todo.md

Quelle: `tasks/wissensmark_umsetzungsplan_claude_code.md`. Reihenfolge P0–P9 ist verbindlich, spätere Pakete bauen auf früheren auf. Ein Paket gilt erst als erledigt, wenn alle DoD-Punkte abgehakt sind und `uv run pytest` grün läuft.

Stand: **P0 bis P8 abgeschlossen.** MVP damit vollständig; P9 (Fragengenerierung per Claude, Post-MVP) ist der nächste Schritt, falls gewünscht.

---

## P0 – Projektgerüst ✅

- [x] `pyproject.toml`: Abhängigkeiten ergänzen (`flask`, `rich`, `pyyaml`; `pytest` als dev-Dependency)
- [x] Ordnerstruktur gemäß Abschnitt 3 anlegen (`src/wissensmark/...`, `docs/`, `data/`, `scripts/`, `tests/`)
- [x] `config.py` (Pfade über `pathlib.Path`, keine Hardcodes)
- [x] `clock.py` (Clock-Protokoll, `SystemClock`, `FixedClock`)
- [x] `db/connection.py`
- [x] `db/schema.py` (CREATE-Statements aus Abschnitt 4, Schemaversion in `meta`-Tabelle)
- [x] `scripts/init_db.py`
- [x] `CLAUDE.md` nach Vorlage aus Abschnitt 8 anlegen
- [x] `lessons.md` anlegen (leer, wird laufend gepflegt)
- [x] `.gitignore` (sqlite, venv, optional `data/markdown/`)
- [x] **DoD:** `uv run scripts/init_db.py` erzeugt DB mit allen Tabellen, Schemaversion 1
- [x] **DoD:** `uv run pytest` grün mit Smoke-Test (Schema + FixedClock)

## P1 – Markdown-Parser ✅

- [x] `importer/md_parser.py` (H1/H2/H3-Struktur) + `importer/frontmatter.py` (Frontmatter, ausgelagert wegen 150-Zeilen-Grenze)
- [x] `importer/block_parser.py` (`game`-, `question`-, `card`-Blöcke) + `importer/blocks.py` (dataclasses) + `importer/block_builders.py` + `importer/kv_block.py` (lenienter key:value-Parser statt YAML)
- [x] Randfall-Tests: CRLF-Dateien
- [x] Randfall-Tests: fehlende Frontmatter
- [x] Randfall-Tests: fehlender `game`-Block (Fallback-Namen — Parsing bleibt robust, Fallback-Namensgenerierung selbst ist P2/Pipeline-Aufgabe, siehe lessons.md)
- [x] Randfall-Tests: verschachtelte/opake Codeblöcke im Lerntext
- [x] Randfall-Tests: fehlende Pflichtfelder
- [x] Randfall-Tests: deutsche Umlaute
- [x] Randfall-Tests: YAML-Optionswerte mit Doppelpunkt im Text
- [x] **DoD:** `05_beispiel_markdown_import.md` wird vollständig und korrekt geparst
- [x] **DoD:** mindestens 15 Parser-Tests grün (28 Importer-Tests, 32 gesamt)

## P2 – Import-Pipeline mit Matching ✅

- [x] `importer/matcher.py` (reine Entscheidungsfunktionen: ID → Hash+Position → neu, für Fragen/Karten)
- [x] Gebiete/Räume matchen abweichend **nur über Position** (order_index), Hash nur für "geändert"-Anzeige — bewusste Abweichung vom wörtlichen Plantext, mit Nutzer abgestimmt (siehe lessons.md), da sonst Tippfehlerkorrekturen den Spielfortschritt (base_stability/active_pressure am area_id) zerstören würden
- [x] `importer/validator.py` (Pflichtfelder nach 03_markdown_standard.md, Poolgrößen-Warnungen nach `game/rules_config.py`)
- [x] `importer/pipeline.py` + `pipeline_build.py`/`pipeline_build_room.py`/`pipeline_build_content.py` (Vorschau, reine DB-Lesezugriffe) + `pipeline_apply.py` (Übernahme, einziger Schreib-/Commit-Schritt)
- [x] `db/repo_structure.py`/`repo_areas.py`/`repo_rooms.py`/`repo_questions.py`/`repo_cards.py`/`repo_common.py` (Persistenz, in P2 zusätzlich zu den ursprünglich für P2 vorgesehenen Dateien nötig geworden)
- [x] `importer/report.py` (rich-Tabellen: Struktur, Fragen/Karten, Warnungen, Archivierungs-Summary)
- [x] `scripts/import_markdown.py` (Vorschau anzeigen, Bestätigung abfragen, dann übernehmen; UTF-8-Stdout-Fix für Windows-Konsolen)
- [x] Kein automatisches Rückschreiben ins Markdown
- [x] Archivieren statt Löschen (`is_archived`/`status='archived'`, nie DELETE)
- [x] Idempotenz-Test: Reimport ohne Änderung erzeugt null Änderungen
- [x] **DoD:** Frage im Markdown ändern, reimportieren → Update über ID, Verlauf bleibt erhalten
- [x] **DoD:** Frage entfernen, reimportieren → Status `archived`
- [x] **DoD:** Idempotenz-Test grün
- [x] `content_mapping`-Tabelle (aus P0-Schema) bewusst nicht genutzt — Matching läuft über `order_index` (Struktur) bzw. `external_id`+`content_hash` (Fragen/Karten) direkt, siehe lessons.md
- [x] Nachtrag P0: `db/schema.py` war mit 171 Zeilen über dem Limit, gesplittet in `schema_structure.py`/`schema_content.py`

## P3 – Engine-Kern: Stabilität, Druck, Freischaltung ✅

- [x] `game/rules_config.py` (alle Konstanten aus Abschnitt 5, um STABILITY_MIN/MAX, PRESSURE_MIN/MAX, UNSTABLE_THRESHOLD ergänzt)
- [x] `game/stability.py` (base/effective stability, Delta mit Klemmung 0..5)
- [x] `game/pressure.py` (active/decay/display pressure, Delta mit Klemmung 0..3)
- [x] `game/unlocking.py` (Gebiets- und Boss-Freischaltung)
- [x] `game/area_status.py` (Statusübergänge: sichern → befestigen → meistern)
- [x] Reine Funktionen, Clock nur als Parameter, keine DB-Zugriffe (per grep verifiziert: kein Flask/sqlite3-Import in game/)
- [x] Szenariotabelle aus "Beschlussfassung 2.0 Abschnitt 1" existiert nicht als Datei im Repo → 7 Zeilen selbst aus der Formel in Umsetzungsplan Abschnitt 5 abgeleitet (deckt alle vier Bedingungen einzeln ab), siehe lessons.md
- [x] Zeitverfall-Grenzwerte getestet: Tag 6/7/13/14/20/21
- [x] Gebietsfreischaltung „2 der vorherigen 3“ getestet (inkl. „nur die letzten 3 zählen“)
- [x] Statusübergänge sichern → befestigen → meistern getestet
- [x] **DoD:** alle Szenarien grün (49 neue Tests, 108 gesamt)
- [x] **DoD:** kein Engine-Modul importiert Flask oder sqlite3

## P4 – Lerneinheiten-Engine ✅

- [x] `game/grading.py` (MC-Prüfung; Zahlenparser mit dt./engl. Dezimaltrennzeichen, optionaler Einheit, Toleranz)
- [x] `game/selection.py` (Fragenrotation, Fehlerhistorie, Kartenauswahl mit Gebiets-Fallback bei < 5 Karten)
- [x] `game/units/base.py` (UnitOutcome/ResultCategory, inkl. `pressure_absolute` für den Boss-Sonderfall)
- [x] `game/units/encounter.py`
- [x] `game/units/kartenrast.py`
- [x] `game/units/rechenraetsel.py`
- [x] `game/units/fehlerpfad.py`
- [x] `game/units/bosskampf.py` (Mix-Logik nach `rules_config.py`: bis zu 3 Fehlerfragen, bis zu 2 Rechenaufgaben, Rest MC — **weicht bewusst von der 70/20/10-Prozentangabe in 07_lerneinheiten.md ab**, Umsetzungsplan ist bei Widersprüchen verbindlich, siehe lessons.md; 8/10-Bewertungsregel als prozentualer Schwellenwert)
- [x] `game/recommender.py` (nächste Aktion nach exakter Prioritätsreihenfolge aus 07_lerneinheiten.md, Rückkehrer-Quest-Erkennung)
- [x] Zahlenparser-Tests: `25`, `25 %`, `25,0`, `24,5`, `25.5`
- [x] Boss-Mix-Tests: keine Fehler / 1 Fehler / keine Rechenaufgaben (plus Auffüll-Randfall und Dedup-Test)
- [x] **DoD:** Ergebniskategorien aller fünf Einheiten entsprechen exakt `07_lerneinheiten.md`
- [x] **DoD:** Boss-Mix-Tests grün
- [x] **DoD:** Zahlenparser-Tests grün (56 neue Tests, 164 gesamt)

## P5 – Flask-Grundgerüst, Weltkarte, Gebietsansicht ✅

- [x] App-Factory (`web/__init__.py`, Clock/DB-Pfad injizierbar für Tests)
- [x] `web/views_map.py` (Weltkarte als stilisierte Liste/Grid, Statusdarstellung inkl. 🔒 für verschlossen)
- [x] `web/views_area.py` (Gebietsansicht, Räume, Stabilitätsanzeige inkl. Verfall, Aktionen je Raum-Fallback)
- [x] `web/area_state.py` (gemeinsamer Anzeige-Zustand, nicht im Plan explizit benannt, aber nötig, um Duplikation zwischen Map/Area-View zu vermeiden)
- [x] Basistemplates (`base.html`, `map.html`, `area.html`) + `static/style.css`, Dark-Academy-Grundstil (schlicht)
- [x] **DoD:** nach Import der Beispieldatei sind Weltkarte und beide Gebiete korrekt dargestellt (per Flask-Test-Client und echtem Dev-Server + curl verifiziert)
- [x] **DoD:** gesperrte Gebiete als verschlossen erkennbar (Test deckt echten Freischalt-Fall ab; dabei einen echten Bug gefunden und behoben: `area_unlocked()` bekam versehentlich den Schleifenzähler statt `order_index`, siehe lessons.md)
- [x] Manuelle Prüfung: echter Flask-Dev-Server gestartet, Weltkarte/Gebietsansicht/404/CSS per curl verifiziert. Kein Browser-Screenshot möglich (kein chromium-cli/Playwright in dieser Umgebung installiert)

## P6 – Einheiten-UI ✅

- [x] `web/views_unit.py` (Aggregator) + `views_unit_start.py`/`views_unit_step.py`/`views_unit_result.py` (Aufteilung wegen 150-Zeilen-Grenze, wie schon bei P2/P3 antizipiert) + `unit_blueprint.py`/`unit_session.py`/`unit_selection.py`/`unit_apply.py`/`unit_evaluate.py`
- [x] Templates: `unit_question.html` (Encounter + Rechenrätsel + Fehlerpfad, ein Template für MC/Rechenaufgabe), `unit_card.html` (Kartenrast), `unit_result.html` (gemeinsame Ergebnisseite); Links dafür in `area.html` ergänzt
- [x] Ablauf: Start (Raum/Gebiet) → Schritt (Frage/Karte, direktes Feedback) → Ergebnis (Kategorie, Wirkung, Folgeempfehlung)
- [x] Session-Zustand: laufender Durchlauf (welche Fragen/Karten, Fortschritt) in Flasks signierter Session-Cookie; Historie/Endergebnis in `unit_sessions`/`answers` (siehe lessons.md zur Aufteilung)
- [x] `db/repo_progress.py` (Sessions/Antworten), `db/repo_error_history.py` (Fehlerpfad-Query), Erweiterungen an `repo_areas.py`/`repo_rooms.py`/`repo_questions.py`/`repo_cards.py` für Fortschritts-Updates und Einzelabruf
- [x] `game/units/base.py` um `SUCCESS_CATEGORIES = {"triumph", "erfolg"}` ergänzt (bestimmt Raumabschluss und `last_success_at`-Update)
- [x] **DoD:** kompletter Durchstich – Encounter spielen, Stabilität/Druck ändern sich sichtbar, Raum abgeschlossen, Empfehlung erscheint (manuell per curl UND als pytest verifiziert; zusätzlich Kartenrast/Rechenrätsel/Fehlerpfad End-to-End getestet, auch wenn nur Encounter explizit gefordert war)

## P7 – Bosskampf und Gebietsabschluss ✅

- [x] Boss-UI (`unit_question.html` zeigt bei Bosskampf ein Bosskampf-Banner mit Bossname; `unit_result.html` zeigt kategorienspezifischen Fließtext für Triumph/Rückschlag/Zurückgedrängt)
- [x] Freischaltprüfung in der Gebietsansicht mit Begründung bei Sperre (`area_state.py::boss_lock_reasons`, listet alle vier Bedingungen aus `unlocking.py::boss_unlocked` einzeln als Klartext auf)
- [x] `web/unit_selection.py::select_for_bosskampf` (Fehlerfragen/Rechenaufgaben/MC gebietsweit über `repo_questions.py::get_active_questions_for_area_by_type`, Mix über `game/units/bosskampf.py::build_boss_mix`)
- [x] `web/views_unit_start.py::start_boss` (Freischaltprüfung vor Start, sonst stiller Redirect wie beim Fehlerpfad)
- [x] `web/unit_status_progress.py` (neu, hält `unit_apply.py` unter der 150-Zeilen-Grenze): orchestriert sichern/befestigen/meistern über die bereits vorhandenen reinen Funktionen aus `game/area_status.py`
- [x] Sichern bei Bosskampf-Triumph (≥ 80 %), `secured_at` wird gesetzt
- [x] Boss-verwundet- (60–79 %, Gegnerdruck +1) und Zurückgedrängt-Pfad (< 60 %, Gegnerdruck absolut auf 3/3) - Ergebnisregel bereits in P4 implementiert und getestet, hier erstmals über echte Runden erreichbar
- [x] Befestigen (spätere erfolgreiche Wiederholung ≥ 1 Tag nach Sichern) und Meistern (2. spätere erfolgreiche Wiederholung bei Gegnerdruck 0) über `repo_progress.py::count_successful_sessions_since`
- [x] **DoD:** Gebiet vollständig von „entdeckt” bis „gesichert” spielbar (`tests/web/test_views_boss.py`, per pytest UND curl gegen echten Dev-Server mit der Konzept-Beispieldatei verifiziert)
- [x] **DoD-Abweichung dokumentiert:** Die im Umsetzungsplan als P7-DoD-Beispiel genannte Zahl „Scheitern mit 6/10” widerspricht der eigenen, bereits in P4 getesteten Boss-Ergebnistabelle (6/10 = 60 % fällt in die 60–79-%-Stufe „Rückschlag”, nicht „Zurückgedrängt”); getestet wurde stattdessen die tatsächlich korrekte Schwelle < 60 % (siehe lessons.md)
- [x] **Nachträgliche Korrektur (Nutzer-Feedback nach eigenem Testen):** Boss-Freischaltung verlangte ursprünglich nur `BOSS_UNLOCK_ROOMS` (3) abgeschlossene Räume, nicht ALLE Räume des Gebiets — bei mehr als 3 Räumen ließ sich der Boss dadurch vorzeitig freischalten. `unlocking.py::boss_unlocked` verlangt jetzt `completed_rooms >= total_rooms` (mit `total_rooms >= BOSS_UNLOCK_ROOMS` als Mindestgröße), neuer Regressionstest `test_boss_stays_locked_until_all_rooms_are_completed_not_just_three` (siehe lessons.md)

## P8 – Startseite, Empfehlung, Rückkehrer-Quest ✅

- [x] Startseite nach `04_ui_und_optik.md` (Begrüßung, aktuelles Ziel, empfohlene Aktion mit Grund, Weltstatus) — als Block oberhalb der bestehenden Weltkarte auf `/` gerendert, bewusst keine eigene Route (siehe lessons.md)
- [x] `game/recommender.py::find_current_area` (neu): wählt das erste freigeschaltete, noch nicht gesicherte Gebiet als "aktuelles Ziel"
- [x] `web/start_state.py` (neu): reine Aggregation bereits berechneter Gebiets-Zustände zu aktuellem Ziel, Empfehlung, Weltstatus-Zählung, Rückkehrer-Quest-Gebiet
- [x] Rückkehrer-Quest-Banner und -Ablauf (Kartenrast/Encounter setzt Zeitdruck des gewählten Gebiets zurück) — der Reset selbst brauchte keinen neuen Code, `last_success_at` wird bei jedem Erfolg ohnehin schon gesetzt (P6), der Verfall wird nie gespeichert, nur live berechnet (P3)
- [x] **DoD:** mit `FixedClock` 25 Tage vorspulen → Rückkehrer-Quest erscheint (`tests/web/test_views_start.py`)
- [x] **DoD:** erfolgreiche Kartenrast setzt `last_success_at`, Archivschatten verschwindet (derselbe Test, zweiter Teil)

**→ Ende des MVP nach P8.**

## P9 – Fragengenerierung per Claude (Post-MVP) ✅

- [x] `docs/prompts/fragengenerierung.md` ins Repo übernommen (lag bereits unter einem anderen Dateinamen vor, `git mv` auf den im Plan genannten Pfad, siehe lessons.md)
- [x] Review-Ansicht im Web-UI (`web/views_review.py`, Route `/review`): Liste aller `draft`/`needs_review`-Fragen samt Gebiets-/Raumkontext, Aktionen `active`/`needs_review`/`disabled`
- [x] `db/repo_questions.py::get_questions_by_statuses`/`update_question_status` (neu)
- [x] Nav-Link "Review" im Header (`base.html`), damit die Ansicht ohne URL-Kenntnis erreichbar ist
- [x] Importwarnung aus P2 verlinkt die Prompt-Vorlage als nächsten Schritt (`validator.py`, beide Poolgrößen-Warnungen von Raum und Gebiet)
- [x] **DoD:** draft-Fragen erzeugen (Test-Fixture statt Live-Claude-Aufruf, wie schon in P6–P8 wegen Poolgrößen-Anforderungen üblich, siehe lessons.md), importieren, in Review-Ansicht auf `active` setzen, erscheinen im Encounter-Pool (`tests/web/test_views_review.py`)
- [x] **DoD:** vor Freigabe erscheinen sie in keiner Lerneinheit (Encounter bleibt unverfügbar, solange nur die eine aktive Frage unter `ROOM_MC_MIN` liegt)

---

## Laufende Hinweise (nicht paketgebunden)

- [ ] Vor jeder Änderung: betroffene Tests identifizieren
- [ ] Nach jeder Änderung: `uv run pytest`
- [ ] Neue Spielregeln immer zuerst als Test aus der Konzepttabelle, dann Implementierung
- [ ] Erkenntnisse laufend in `lessons.md` festhalten
- [ ] `CLAUDE.md`-Abschnitt „Aktueller Stand“ nach jedem Paket aktualisieren
- [ ] 150-Zeilen-Grenze im Blick behalten, v. a. bei `pipeline.py` und `bosskampf.py` (ggf. splitten)
