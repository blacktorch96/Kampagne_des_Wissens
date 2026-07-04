# Wissensmark – RPG-Lerntool – Umsetzungsplan für Claude Code

Stand: 2026-07-05
Basis: Konzeptdokumente 00 bis 07 inklusive Beschlussfassung 2.0

Dieses Dokument ist die Arbeitsgrundlage für die Implementierung mit Claude Code. Es definiert Stack, Architektur, Datenmodell, Projektstruktur und die Arbeitspakete. Jedes Arbeitspaket ist so geschnitten, dass es in einer Claude-Code-Session abgeschlossen und getestet werden kann.

---

## 1. Technischer Rahmen

| Thema | Festlegung |
|---|---|
| Sprache | Python 3.12+ |
| Paketmanagement | uv (Astral), `pyproject.toml`-basiert |
| Web-Framework | Flask mit Blueprints |
| Datenbank | SQLite, Zugriff über `sqlite3` der Standardbibliothek, keine ORM im MVP |
| Templates | Jinja2 (Flask-Standard), minimales CSS ohne Framework-Ballast |
| CLI-Ausgaben | `rich` für Import-Werkzeug und Wartungsskripte |
| Tests | `pytest`, Engine-Logik zu 100 % ohne Flask testbar |
| Markdown-Parsing | eigener Parser für Struktur und Blöcke, `python-frontmatter` oder `PyYAML` für YAML |
| Entwicklung | Windows |
| Betrieb | Linux (später Raspberry Pi oder Homeserver denkbar) |
| Fragengenerierung | Claude (z. B. Opus) über Prompt-Vorlage, markdown-first (Post-MVP, Arbeitspaket P9) |

### Verbindliche Code-Konventionen

- Maximal 150 Zeilen pro Python-Datei. Module werden entsprechend geschnitten, nicht Funktionen gequetscht.
- Alle Methoden und Funktionen erhalten Docstrings.
- Keine Pfad-Hardcodes: `pathlib.Path` überall, Konfiguration über `config.py` plus Umgebungsvariablen.
- Zeitlogik nie über `datetime.now()` direkt in der Engine. Ein `Clock`-Protokoll wird injiziert, damit Zeitverfall testbar ist.
- Dateien in UTF-8 ohne BOM. Beim Lesen von Markdown Zeilenenden tolerant behandeln (CRLF und LF), beim Schreiben Original erhalten.
- Alle Spielregeln (Schwellenwerte, Poolgrößen, Verfallstage) liegen als Konstanten in `game/rules_config.py`, nicht verstreut im Code.

---

## 2. Architekturüberblick

Drei klar getrennte Schichten:

```text
┌─────────────────────────────────────────────┐
│ Flask-App (web/)                            │
│ Blueprints, Templates, keine Spielregeln    │
├─────────────────────────────────────────────┤
│ Game-Engine (game/) + Import (importer/)    │
│ Pure Python, keine Flask-Abhängigkeit,      │
│ vollständig mit pytest testbar              │
├─────────────────────────────────────────────┤
│ Persistenz (db/)                            │
│ SQLite-Zugriff, Schema, Repositories        │
└─────────────────────────────────────────────┘
```

Kernprinzip: Die Engine kennt weder HTTP noch Templates. Flask ruft Engine-Funktionen auf und rendert deren Ergebnis. Das erlaubt später eine CLI oder eine API ohne Umbau, und es macht die Regelmechanik vollständig unit-testbar.

---

## 3. Projektstruktur

```text
wissensmark/
├── pyproject.toml
├── CLAUDE.md
├── PROJECT_CONVENTIONS.md        (Verweis auf bestehende Konventionen)
├── todo.md
├── lessons.md
├── docs/
│   ├── konzept/                  (Konzeptdateien 00–07)
│   └── umsetzungsplan.md         (dieses Dokument)
├── data/
│   ├── wissensmark.sqlite          (gitignored)
│   └── markdown/                 (Lernskripte, optional gitignored)
├── src/
│   └── wissensmark/
│       ├── __init__.py
│       ├── config.py
│       ├── clock.py              (Clock-Protokoll + SystemClock + FixedClock)
│       ├── db/
│       │   ├── __init__.py
│       │   ├── connection.py
│       │   ├── schema.py         (CREATE-Statements, Schemaversion)
│       │   ├── repo_structure.py (Regionen, Gebiete, Räume)
│       │   ├── repo_content.py   (Fragen, Karten, Mapping)
│       │   └── repo_progress.py  (Sessions, Antworten, Status)
│       ├── importer/
│       │   ├── __init__.py
│       │   ├── md_parser.py      (Struktur: Frontmatter, Überschriften)
│       │   ├── block_parser.py   (game-, question-, card-Blöcke)
│       │   ├── matcher.py        (ID- und Hash-Matching)
│       │   ├── validator.py      (Pflichtfelder, Poolgrößen-Warnungen)
│       │   ├── pipeline.py       (Ablauf, Vorschau, Übernahme)
│       │   └── report.py         (rich-Ausgabe der Import-Vorschau)
│       ├── game/
│       │   ├── __init__.py
│       │   ├── rules_config.py   (alle Konstanten der Beschlussfassung 2.0)
│       │   ├── stability.py      (base/effective stability, decay)
│       │   ├── pressure.py       (active/decay/display pressure)
│       │   ├── area_status.py    (Hauptstatus-Übergänge, sichern/befestigen/meistern)
│       │   ├── unlocking.py      (Gebiets- und Boss-Freischaltung)
│       │   ├── units/
│       │   │   ├── __init__.py
│       │   │   ├── base.py       (Ergebniskategorien, gemeinsamer Ablauf)
│       │   │   ├── encounter.py
│       │   │   ├── kartenrast.py
│       │   │   ├── rechenraetsel.py
│       │   │   ├── fehlerpfad.py
│       │   │   └── bosskampf.py  (Mix-Logik, Fallbacks, 8/10-Regel)
│       │   ├── selection.py      (Fragenauswahl, Rotation, Fehlerhistorie)
│       │   ├── grading.py        (MC-Prüfung, Zahlenparser mit Toleranz/Einheit)
│       │   └── recommender.py    (nächste Aktion, Rückkehrer-Quest)
│       └── web/
│           ├── __init__.py       (App-Factory)
│           ├── views_map.py      (Weltkarte, Startseite)
│           ├── views_area.py     (Gebietsansicht)
│           ├── views_unit.py     (Einheiten-Durchführung)
│           ├── views_import.py   (Import-Ansicht)
│           ├── templates/
│           └── static/
├── scripts/
│   ├── import_markdown.py        (CLI-Import mit rich)
│   └── init_db.py
└── tests/
    ├── conftest.py               (FixedClock, In-Memory-DB, Fixtures)
    ├── importer/
    ├── game/
    └── web/
```

Die Aufteilung ist bewusst kleinteilig, damit die 150-Zeilen-Grenze ohne Verrenkungen eingehalten wird. Erfahrungswert: `bosskampf.py`, `pipeline.py` und `matcher.py` sind die Kandidaten, die bei Bedarf weiter gesplittet werden.

---

## 4. Datenmodell (SQLite)

Schemaversion wird in einer `meta`-Tabelle geführt. Migrationen im MVP als nummerierte SQL-Skripte, kein Alembic.

### Strukturtabellen

```sql
CREATE TABLE regions (
    id INTEGER PRIMARY KEY,
    external_id TEXT UNIQUE,          -- ID aus Markdown, kann NULL sein
    title TEXT NOT NULL,
    game_name TEXT,
    source_file TEXT NOT NULL,
    unlock_mode TEXT NOT NULL DEFAULT 'first_three_then_previous_two',
    decay_mode TEXT NOT NULL DEFAULT 'simple_7_14_21',
    created_at TEXT NOT NULL,
    updated_at TEXT NOT NULL
);

CREATE TABLE areas (
    id INTEGER PRIMARY KEY,
    region_id INTEGER NOT NULL REFERENCES regions(id),
    external_id TEXT UNIQUE,
    title TEXT NOT NULL,
    game_name TEXT,
    boss_name TEXT,
    boss_question_count INTEGER NOT NULL DEFAULT 10,
    boss_max_errors INTEGER NOT NULL DEFAULT 2,
    order_index INTEGER NOT NULL,
    main_status TEXT NOT NULL DEFAULT 'entdeckt',
        -- verschlossen|entdeckt|betreten|gesichert|befestigt|gemeistert
    base_stability INTEGER NOT NULL DEFAULT 0,   -- 0..5
    active_pressure INTEGER NOT NULL DEFAULT 0,  -- 0..3
    last_success_at TEXT,                        -- ISO-Datum
    secured_at TEXT,
    is_archived INTEGER NOT NULL DEFAULT 0
);

CREATE TABLE rooms (
    id INTEGER PRIMARY KEY,
    area_id INTEGER NOT NULL REFERENCES areas(id),
    external_id TEXT UNIQUE,
    title TEXT NOT NULL,
    game_name TEXT,
    encounter_name TEXT,
    preferred_unit TEXT,
    order_index INTEGER NOT NULL,
    is_completed INTEGER NOT NULL DEFAULT 0,
    is_archived INTEGER NOT NULL DEFAULT 0
);
```

Abgeleitete Werte wie `decay_pressure`, `effective_stability`, `display_pressure` und `is_unstable` werden **nicht** gespeichert, sondern von der Engine aus `last_success_at`, `base_stability` und `active_pressure` berechnet. Eine einzige Quelle der Wahrheit verhindert Inkonsistenzen.

### Inhaltstabellen

```sql
CREATE TABLE questions (
    id INTEGER PRIMARY KEY,
    room_id INTEGER NOT NULL REFERENCES rooms(id),
    external_id TEXT UNIQUE,
    qtype TEXT NOT NULL,              -- multiple_choice|calculation
    status TEXT NOT NULL DEFAULT 'draft',
        -- draft|active|disabled|needs_review|archived
    question TEXT NOT NULL,
    options_json TEXT,                -- nur MC: {"A": "...", ...}
    answer TEXT NOT NULL,             -- MC: Buchstabe; calc: Zahl als Text
    unit TEXT,
    tolerance REAL,
    difficulty INTEGER DEFAULT 1,
    tags TEXT,
    hint TEXT,
    explanation TEXT,
    origin TEXT NOT NULL DEFAULT 'markdown',
        -- markdown|manual|generated|from_card
    source_card_id INTEGER REFERENCES cards(id),
    content_hash TEXT NOT NULL,
    created_at TEXT NOT NULL,
    updated_at TEXT NOT NULL
);

CREATE TABLE cards (
    id INTEGER PRIMARY KEY,
    room_id INTEGER NOT NULL REFERENCES rooms(id),
    external_id TEXT UNIQUE,
    status TEXT NOT NULL DEFAULT 'active',
    front TEXT NOT NULL,
    back TEXT NOT NULL,
    origin TEXT NOT NULL DEFAULT 'markdown',
    content_hash TEXT NOT NULL,
    created_at TEXT NOT NULL,
    updated_at TEXT NOT NULL
);
```

`auto_gradable` ist keine Spalte, sondern eine Regel: `questions` sind automatisch bewertbar, `cards` nicht. Aus Karten erzeugte MC-Fragen landen als `questions` mit `origin = 'from_card'` und Verweis auf die Quellkarte.

### Mapping- und Verlaufstabellen

```sql
CREATE TABLE content_mapping (
    id INTEGER PRIMARY KEY,
    object_type TEXT NOT NULL,        -- region|area|room|question|card
    object_id INTEGER NOT NULL,
    content_hash TEXT NOT NULL,
    source_file TEXT NOT NULL,
    position_path TEXT NOT NULL,      -- z. B. "1/2/3" für H1/H2/H3-Index
    last_seen_at TEXT NOT NULL
);

CREATE TABLE unit_sessions (
    id INTEGER PRIMARY KEY,
    unit_type TEXT NOT NULL,
        -- encounter|kartenrast|rechenraetsel|fehlerpfad|bosskampf
    area_id INTEGER NOT NULL REFERENCES areas(id),
    room_id INTEGER REFERENCES rooms(id),
    started_at TEXT NOT NULL,
    finished_at TEXT,
    result_category TEXT,
        -- triumph|erfolg|rueckschlag|zurueckgedraengt
    score_correct INTEGER,
    score_total INTEGER,
    stability_delta INTEGER DEFAULT 0,
    pressure_delta INTEGER DEFAULT 0
);

CREATE TABLE answers (
    id INTEGER PRIMARY KEY,
    session_id INTEGER NOT NULL REFERENCES unit_sessions(id),
    question_id INTEGER REFERENCES questions(id),
    card_id INTEGER REFERENCES cards(id),
    given_answer TEXT,
    is_correct INTEGER,               -- NULL bei Karten
    self_rating TEXT,                 -- gewusst|unsicher|nicht_gewusst
    answered_at TEXT NOT NULL
);
```

Der Fehlerpfad speist sich aus `answers` mit `is_correct = 0` oder `self_rating IN ('unsicher', 'nicht_gewusst')`, gruppiert nach Gebiet, jüngste Fehler zuerst, bereits erfolgreich wiederholte Fragen nachrangig.

---

## 5. Regelkonstanten (`game/rules_config.py`)

Alle Werte der Beschlussfassung 2.0 an einem Ort:

```python
# Zeitverfall (Tage seit last_success_at -> decay_pressure)
DECAY_THRESHOLDS = {7: 1, 14: 2, 21: 3}

# Einheitengrößen
ENCOUNTER_QUESTIONS = 3
KARTENRAST_CARDS = 5
FEHLERPFAD_QUESTIONS = 3
RECHENRAETSEL_MIN, RECHENRAETSEL_MAX = 1, 3

# Boss
BOSS_QUESTION_COUNT = 10
BOSS_MAX_ERRORS = 2
BOSS_ERROR_SHARE_MAX = 3        # bis zu 3 Fragen aus Fehlerhistorie
BOSS_CALC_SHARE_MAX = 2         # bis zu 2 Rechenaufgaben

# Poolgrößen
ROOM_MC_MIN = 3                 # unter 3: Encounter nicht verfügbar
ROOM_MC_RECOMMENDED = 5
AREA_BOSS_POOL_MIN = 10
AREA_BOSS_POOL_RECOMMENDED = 15

# Freischaltung
FREE_AREAS = 3
UNLOCK_REQUIRED_SECURED = 2     # 2 der vorherigen 3 gesichert
BOSS_UNLOCK_ROOMS = 3
BOSS_UNLOCK_EFF_STABILITY = 3
```

Kernformeln (Referenz für die Implementierung):

```python
effective_stability = max(0, base_stability - decay_pressure)
display_pressure   = max(active_pressure, decay_pressure)
is_unstable        = display_pressure >= 3

boss_unlocked = (
    completed_rooms >= BOSS_UNLOCK_ROOMS
    and effective_stability >= BOSS_UNLOCK_EFF_STABILITY
    and active_pressure < 3
    and active_auto_gradable_pool >= AREA_BOSS_POOL_MIN
)
```

Wichtig aus Beschlussfassung 2.0: `active_pressure` senkt keine Stabilität, `decay_pressure` blockiert den Boss nur indirekt über `effective_stability`. Jede Verfallsquelle hat genau einen Wirkungskanal.

---

## 6. Arbeitspakete für Claude Code

Jedes Paket hat einen klaren Scope, eine Definition of Done und ist einzeln testbar. Reihenfolge ist verbindlich, weil spätere Pakete auf früheren aufbauen. Pro Paket eine Claude-Code-Session, bei P2 und P4 gegebenenfalls zwei.

### P0 – Projektgerüst

**Scope:** `uv init`, `pyproject.toml` mit Abhängigkeiten (flask, rich, pyyaml, pytest als dev), Ordnerstruktur wie oben, `config.py`, `clock.py`, `db/connection.py`, `db/schema.py`, `scripts/init_db.py`, leere `CLAUDE.md` nach Vorlage aus Abschnitt 8, `.gitignore` (sqlite, venv, `data/markdown/` optional).

**DoD:** `uv run scripts/init_db.py` erzeugt die Datenbank mit allen Tabellen und Schemaversion 1. `uv run pytest` läuft grün mit einem Smoke-Test, der Schema und FixedClock prüft.

### P1 – Markdown-Parser

**Scope:** `md_parser.py` und `block_parser.py`. Frontmatter lesen, H1/H2/H3-Struktur extrahieren, `game`-, `question`- und `card`-Blöcke als Datenobjekte (dataclasses) parsen. Reine Funktionen, keine DB.

**Randfälle, die Tests abdecken müssen:** CRLF-Dateien, fehlende Frontmatter, `game`-Block fehlt (Fallback-Namen), verschachtelte Codeblöcke im Lerntext, fehlende Pflichtfelder, deutsche Umlaute, YAML-Optionswerte mit Doppelpunkt im Text.

**DoD:** `05_beispiel_markdown_import.md` wird vollständig und korrekt geparst; mindestens 15 Parser-Tests grün.

### P2 – Import-Pipeline mit Matching

**Scope:** `matcher.py` (ID-Match, dann Content-Hash plus Position), `validator.py` (Pflichtfelder, Poolgrößen-Warnungen nach Abschnitt 5), `pipeline.py` (Vorschau bauen, nach Bestätigung in SQLite übernehmen, nicht mehr gefundene Objekte auf `archived`), `report.py` und `scripts/import_markdown.py` mit rich-Tabellen für neu/geändert/archiviert/Warnungen.

**Verbindliche Regeln:** Match-Reihenfolge ID → Hash+Position → neu. Kein automatisches Rückschreiben ins Markdown im MVP. Archivieren statt löschen. Reimport derselben Datei ohne Änderung erzeugt null Änderungen (Idempotenz-Test).

**DoD:** Beispieldatei importieren, Frage im Markdown ändern, reimportieren: geänderte Frage wird über ID aktualisiert, Verlauf bleibt. Frage entfernen, reimportieren: Status `archived`. Idempotenz-Test grün.

### P3 – Engine-Kern: Stabilität, Druck, Freischaltung

**Scope:** `stability.py`, `pressure.py`, `unlocking.py`, `area_status.py`. Alles reine Funktionen über dataclass-Zustände, Clock injiziert, keine DB-Zugriffe (Repos liefern Zustände, Engine rechnet).

**Testpflicht:** Die Szenariotabelle aus Beschlussfassung 2.0 Abschnitt 1 wird 1:1 als parametrisierter pytest übernommen (7 Zeilen, erwartetes `boss_unlocked` je Zeile). Zusätzlich: Zeitverfall-Grenzwerte an Tag 6/7/13/14/20/21, Gebietsfreischaltung „2 der vorherigen 3“, Statusübergänge sichern → befestigen → meistern.

**DoD:** Alle Szenarien grün, kein Engine-Modul importiert Flask oder sqlite3.

### P4 – Lerneinheiten-Engine

**Scope:** `selection.py`, `grading.py`, `units/*`, `recommender.py`.

- `grading.py`: MC-Prüfung; Zahlenparser für Rechenantworten mit deutschem und englischem Dezimaltrennzeichen, optionaler Einheit, Toleranz (akzeptiert `25`, `25 %`, `25,0`, `24,5`, `25.5`).
- `selection.py`: Fragenrotation (zuletzt gesehene nachrangig), Fehlerhistorie für Fehlerpfad, Kartenauswahl mit Gebiets-Fallback bei unter 5 Karten im Raum.
- `units/bosskampf.py`: Mix-Logik mit Fallbacks (bis zu 3 Fehlerfragen, bis zu 2 Rechenaufgaben, Rest MC, Auffüllen wenn Quellen fehlen), Bewertung 8/10.
- `recommender.py`: Entscheidungslogik aus `07_lerneinheiten.md` plus Rückkehrer-Quest-Erkennung (mehrere Gebiete mit `decay_pressure == 3` oder längere Inaktivität; Auswahl des Gebiets mit höchster `base_stability` unter den verfallenen).

**DoD:** Ergebniskategorien aller fünf Einheiten entsprechen exakt den Tabellen aus `07_lerneinheiten.md`; Boss-Mix-Tests für die drei Beispielszenarien (keine Fehler, 1 Fehler, keine Rechenaufgaben) grün; Zahlenparser-Tests grün.

### P5 – Flask-Grundgerüst, Weltkarte, Gebietsansicht

**Scope:** App-Factory, `views_map.py`, `views_area.py`, Basistemplates. Weltkarte als stilisierte Liste/Grid mit Statusdarstellung (Nebel, Banner, Risse als Icon/Text, noch keine echte Kartengrafik). Gebietsansicht mit Räumen, Werten (Stabilität mit Anzeige „5/5, aktuell wirksam 2/5“ bei Verfall), verfügbaren Aktionen je Raum-Fallback-Logik.

**DoD:** Nach Import der Beispieldatei sind Weltkarte und beide Gebiete korrekt dargestellt, gesperrte Gebiete als verschlossen erkennbar. Dark-Academy-Grundstil, aber bewusst schlicht.

### P6 – Einheiten-UI

**Scope:** `views_unit.py` und Templates für Encounter, Kartenrast, Rechenrätsel, Fehlerpfad. Ablauf: Einstiegstext → Aufgaben → direktes Feedback → Ergebnisseite mit Kategorie, Wirkung und Folgeempfehlung. Session-Zustand serverseitig in `unit_sessions`.

**DoD:** Kompletter Durchstich: Encounter im Beispielgebiet spielen, Stabilität und Druck ändern sich sichtbar, Raum wird abgeschlossen, Empfehlung erscheint.

### P7 – Bosskampf und Gebietsabschluss

**Scope:** Boss-UI, Freischaltprüfung in der Gebietsansicht (mit Begründung, warum gesperrt), Sichern bei 8/10, Boss-verwundet- und Zurückgedrängt-Pfade, Befestigen und Meistern über spätere Wiederholungen.

**DoD:** Gebiet vollständig von „entdeckt“ bis „gesichert“ spielbar; Scheitern mit 6/10 setzt `active_pressure` auf 3 und sperrt den Boss nachvollziehbar.

### P8 – Startseite, Empfehlung, Rückkehrer-Quest

**Scope:** Startseite nach `04_ui_und_optik.md` (Begrüßung, aktuelles Ziel, empfohlene Aktion mit Grund, Weltstatus), Rückkehrer-Quest-Banner und -Ablauf (eine Kartenrast oder ein Encounter setzt den Zeitdruck des gewählten Gebiets zurück).

**DoD:** Mit FixedClock 25 Tage vorspulen: Rückkehrer-Quest erscheint, eine erfolgreiche Kartenrast setzt `last_success_at` und der Archivschatten des Gebiets verschwindet.

**Ende des MVP.** Ab hier ist das Tool im Studium einsetzbar.

### P9 – Fragengenerierung per Claude (Post-MVP)

**Grundprinzip: markdown-first.** Die Generierung findet außerhalb des Tools statt. Claude (z. B. Opus, wahlweise in claude.ai oder über Claude Code) erhält die Prompt-Vorlage `docs/prompts/fragengenerierung.md` plus einen Ausschnitt des Lernstoffs und erzeugt fertige `question`-, `card`- und optional `game`-Blöcke im Import-Standard. Diese werden ins Lernskript eingefügt und laufen durch die normale Import-Pipeline aus P2. Das Tool selbst enthält keinen Generator-Code.

**Scope:**
- Prompt-Vorlage `docs/prompts/fragengenerierung.md` (liegt bereits als eigenständiges Dokument vor und wird ins Repo übernommen). Generierte Blöcke tragen `status: draft` und stabile IDs nach vorgegebenem Präfix und fortlaufender Nummerierung.
- Review-Ansicht im Web-UI: Liste aller `draft`-Fragen mit Aktionen `active` setzen, `needs_review` markieren oder `disabled` setzen. Alternativ kann der Status direkt im Markdown geändert und reimportiert werden; die Ansicht ist Komfort, nicht Pflicht.
- Verknüpfung mit den Importwarnungen aus P2: Die Warnmeldung bei zu kleinem Fragenpool nennt die Prompt-Vorlage als empfohlenen nächsten Schritt.

**DoD:** Aus einem Abschnitt des Beispiel-Markdowns werden mit der Vorlage 5 Draft-MC-Fragen erzeugt, per Import übernommen, in der Review-Ansicht auf `active` gesetzt und erscheinen danach im Encounter-Pool. Vor der Freigabe tauchen sie in keiner Lerneinheit auf.

---

## 7. Teststrategie

| Ebene | Werkzeug | Abdeckungsziel |
|---|---|---|
| Engine (`game/`) | pytest, reine Unit-Tests mit FixedClock | vollständig, jede Regel aus Beschlussfassung 2.0 als Test |
| Importer | pytest mit Fixture-Markdown-Dateien (auch CRLF-Variante) | Parser-Randfälle, Matching, Idempotenz, Archivierung |
| Web | wenige Flask-Test-Client-Smoke-Tests pro View | Durchstich, keine UI-Detailtests |

Grundsatz: Die Konzepttabellen (Ergebnisregeln, Boss-Szenarien, Zeitverfall) werden als parametrisierte Tests kodiert. Damit ist das Konzeptdokument gleichzeitig die Testspezifikation, und Regeländerungen fallen sofort auf.

Windows/Linux: CI-lose Absicherung im MVP über `uv run pytest` auf beiden Systemen vor jedem Merge in `main`. Pfad- und Encoding-Fehler sind die wahrscheinlichsten Plattformprobleme, daher die `pathlib`- und UTF-8-Regeln aus Abschnitt 1.

---

## 8. CLAUDE.md-Vorlage für das Repository

```markdown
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
(Arbeitspaket-Fortschritt hier pflegen, z. B. "P3 abgeschlossen,
P4 in Arbeit: selection.py fehlt noch")
```

---

## 9. Arbeitsweise mit Claude Code

Empfohlener Sessionablauf pro Arbeitspaket:

1. `todo.md` mit den DoD-Punkten des Pakets als Checkliste befüllen.
2. Session starten mit Verweis auf Arbeitspaket: „Setze P3 gemäß docs/umsetzungsplan.md Abschnitt 6 um. Beginne mit den Tests aus der Szenariotabelle.“
3. Test-first für Engine-Pakete (P3, P4): Claude Code schreibt zuerst die parametrisierten Tests aus den Konzepttabellen, dann die Implementierung.
4. Abschluss: `uv run pytest`, manuelle Sichtprüfung, `todo.md` abhaken, Erkenntnisse in `lessons.md`, Commit pro Arbeitspaket (oder feingranularer bei P2/P4).
5. `CLAUDE.md`-Abschnitt „Aktueller Stand“ aktualisieren, damit die nächste Session ohne Wiederholung startet.

Die bestehende `settings.json` mit den allow/deny/ask-Regeln für uv und pytest kann unverändert übernommen werden; ergänzen um Erlaubnis für `uv run scripts/*.py`.

---

## 10. Risiken und Beobachtungspunkte

| Risiko | Gegenmaßnahme |
|---|---|
| Parser wird komplexer als geplant (verschachtelte Codeblöcke) | P1 strikt ohne DB halten, Fixture-Dateien früh sammeln, notfalls Blockgrammatik vereinfachen |
| 150-Zeilen-Grenze bei pipeline.py und bosskampf.py | Splitting bereits in Struktur vorgesehen; bei Bedarf `pipeline_preview.py` / `pipeline_apply.py` |
| Fragenpool im echten Studienalltag zu klein | Importwarnungen ab P2 sichtbar; die Prompt-Vorlage (P9) funktioniert markdown-first schon vor der Review-Ansicht und kann sofort genutzt werden |
| Generierte Fragen fachlich fehlerhaft | `status: draft` als Pflicht in der Vorlage; nichts erscheint im Spiel ohne manuelle Freigabe |
| Motivationsloch nach MVP-Fertigstellung | Ende des MVP bewusst nach P8, ab dann echte Nutzung im Semester vor weiterem Ausbau |
| Session-Zustand bei Einheiten (Abbruch mitten im Encounter) | `unit_sessions` ohne `finished_at` gelten als abgebrochen und werden ignoriert; keine Wiederaufnahme im MVP |

## 11. Bewusst nicht im MVP

Kartengrafik statt stilisierter Liste, Klassenwechsel-UI (nur Wissensinquisitor), Rückschreiben von IDs ins Markdown, konfigurierbare Einheitengrößen über die UI, Statistiken/Auswertungen über den Weltstatus hinaus, Mehrbenutzerfähigkeit, Authentifizierung (lokaler Einzelnutzer im Heimnetz).
