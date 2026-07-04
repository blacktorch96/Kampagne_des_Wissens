# Offene Punkte und nächste Entscheidungen

## Bereits festgelegt

| Thema | Entscheidung |
|---|---|
| Karteikarten | Rückmeldung durch Nutzer: Gewusst, Unsicher, Nicht gewusst |
| Multiple Choice | automatische Bewertung |
| Rechenaufgaben | automatische Bewertung mit Antwort, Einheit und Toleranz |
| Bossbewertung | prozentual, bestanden ab 80 % |
| Gegnerdruck | entsteht durch Fehler und Zeit |
| Zeitdruck | aus `last_success_at` berechnet, nicht additiv mehrfach erhöht |
| Sichtbarer Gegnerdruck | `max(active_pressure, decay_pressure)` |
| Instabilität | ab sichtbarem Gegnerdruck 3/3 |
| Gebiet sichern | Boss mit mindestens 80 % bestehen |
| Lerneinheiten | Kartenrast, Encounter, Rechenrätsel, Fehlerpfad, Bosskampf |

## Noch zu entscheiden

### 1. Exakte Anzahl pro Einheit

Aktueller Vorschlag:

```text
Kartenrast: 5 Karten
Encounter: 3 MC-Fragen
Rechenrätsel: 1 bis 3 Aufgaben
Fehlerpfad: 3 frühere Fehler
Bosskampf: 6 bis 10 gemischte Fragen
```

Offen:

- Soll das fest sein oder später konfigurierbar?
- Soll es kurze und lange Varianten geben?

### 2. Boss-Fragenmix

Aktueller Vorschlag:

```text
ca. 70 % Multiple Choice
ca. 20 % Karteikarten
ca. 10 % Rechenaufgaben, falls vorhanden
```

Offen:

- Soll der Mix pro Gebiet automatisch aus vorhandenen Fragen entstehen?
- Soll ein Boss ohne Rechenfragen trotzdem vollwertig sein?
- Sollen Bossfragen bevorzugt aus früheren Fehlern kommen?

### 3. Raumabschluss-Regel

Aktueller Vorschlag:

```text
Ein Raum gilt als abgeschlossen, wenn eine erfolgreiche Lerneinheit darin abgeschlossen wurde.
```

Offen:

- Ist das zu leicht?
- Soll ein Raum mehrere erfolgreiche Einheiten benötigen?
- Soll ein Raum später wieder gefährdet werden können, ohne seinen Abschlussstatus zu verlieren?

### 4. Zeitdruck nach Gebietstatus

MVP-Regel:

```text
7 Tage: Zeitdruck 1/3
14 Tage: Zeitdruck 2/3
21 Tage: Zeitdruck 3/3
```

Spätere Möglichkeit:

- Gesicherte Gebiete verfallen langsamer
- Befestigte Gebiete verfallen noch langsamer
- Gemeisterte Gebiete verfallen am langsamsten

### 5. Automatische Fragengenerierung

Grundsatz:

```text
Automatisch erzeugte Fragen werden als draft gespeichert.
Der Nutzer muss sie prüfen, bevor sie active werden.
```

Offen:

- Wie viele Fragen sollen pro Abschnitt erzeugt werden?
- Soll das Tool automatisch Gegnernamen vorschlagen?
- Soll es automatisch Karteikarten aus Definitionen erzeugen?
- Soll es aus einer Karteikarte automatisch MC-Fragen ableiten?

### 6. Import bei Markdown-Änderungen

Offen:

- Wie werden geänderte Fragen erkannt?
- Was passiert mit Fortschritt, wenn eine Frage gelöscht wurde?
- Soll jede Frage eine stabile ID brauchen?
- Soll das Tool IDs automatisch vergeben können?

### 7. Optische Umsetzung

Aktuelle Richtung:

```text
Ernste Fantasy-Lernkarte
Dark-Academy-Stil
Karte, Dungeons, Siegel, Banner, Lagerfeuer
```

Offen:

- Eher helle Pergamentkarte oder dunkle Dungeonkarte?
- Mehr Textatmosphäre oder mehr Icons?
- Sollen Gegner kleine Illustrationen bekommen oder nur Icons/Namen?

## Mögliche nächste Planungsdateien

- Datenmodell
- konkreter MVP-Scope
- Import-Pipeline
- UI-Wireframes als Text
- Beispiel-Datenbanktabellen
- Fragen-Generator-Konzept
