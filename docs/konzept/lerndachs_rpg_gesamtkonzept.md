# Lerndachs RPG-Lerntool – Gesamtkonzept

Stand: 2026-07-04

Dieses Dokument fasst alle Einzeldateien des Konzeptpakets zusammen.



---

## Datei: 00_konzeptuebersicht.md

# Lerndachs RPG-Lerntool – Konzeptübersicht

Stand: 2026-07-04

## Ziel

Ein persönliches Lerntool für das eigene Studium, das Lernen spielerisch als ernsthafte Fantasy-Abenteuerkampagne umsetzt.

Nicht im Fokus stehen klassische Gamification-Elemente wie Leaderboards, Münzen oder reine Punktesysteme. Stattdessen steht der sichtbare Lernfortschritt im Mittelpunkt: Gebiete werden entdeckt, betreten, gesichert, befestigt und gemeistert.

## Grundidee

Der Nutzer spielt einen Wissensinquisitor in einer ernsten Fantasy-Lernwelt. Markdown-Dateien erzeugen Regionen, Gebiete und Dungeons. In jedem Gebiet gibt es kurze Lern-Encounters mit Multiple-Choice-Fragen, einfachen Rechenaufgaben und Karteikarten. Durch richtige Antworten wird ein Gebiet gesichert. Falsche Antworten erhöhen den Gegnerdruck und können ein Gebiet instabil machen.

Der Lerndachs begleitet den Nutzer als Kartograf, Archivar und Coach.

## Zielgruppe

Zunächst nur für den eigenen Einsatz im Studium. Eine spätere allgemeine Nutzung ist möglich, wird aber noch nicht priorisiert.

## Stilrichtung

Eine Mischung aus:

- Fantasy
- Abenteuerkarte
- Dungeons
- ernster Lernkampagne
- leichtem Humor über Begriffe und Gegnernamen

Der Stil soll nicht albern wirken. Die Welt darf spielerisch sein, bleibt aber grundsätzlich ernst.

## Kernstruktur

| Studium | Spielwelt |
|---|---|
| Modul | Region |
| Kapitel | Gebiet |
| Unterkapitel | Raum im Dungeon |
| Karteikarte | Archivfragment |
| Multiple-Choice-Frage | Encounter |
| Einfache Rechenaufgabe | Rechenrätsel |
| Fehlerwiederholung | Fehlerpfad |
| Kapiteltest | Mini-Boss |
| Modulprüfung | Bosskampf |

## Festgelegte Grundentscheidungen

| Thema | Entscheidung |
|---|---|
| Erstes Ziel | Eigenes Studium |
| Fragetypen | Multiple Choice, einfache Rechenaufgaben, Karteikarten |
| Stil | Spielerisch, Fantasy, Abenteuerkarte, Dungeons, nicht albern |
| Fortschritt | Gebiete sichern und Kapitel freischalten |
| Bewertung | Antworten prüfen, keine Freitextbewertung im MVP |
| Karteikarten | Nutzer bewertet mit „Gewusst“, „Unsicher“, „Nicht gewusst“ |
| Bossbewertung | Prozentual, bestanden ab z. B. 80 % |
| Gegnerdruck | Entsteht durch Fehler und zusätzlich durch Zeit |
| Content-Quelle | Primär Markdown, zusätzlich manuell pflegbar |
| Klasse | Start mit einer Klasse: Wissensinquisitor |
| Begleiter | Lerndachs als Kartograf, Archivar und Coach |
| Freischaltung | Erste drei Gebiete frei, weitere über vorherige gesicherte Gebiete |
| Reihenfolge | Entspricht zunächst der Reihenfolge im Markdown |
| Dungeons | Ein Markdown-Kapitel wird ein Gebiet mit einem Hauptdungeon |
| Sessions | Kurz, typischerweise 2 bis 8 Minuten |
| Technik | Später vermutlich Flask und SQLite, aktuell nur Konzept |

## Arbeitstitel

- Lerndachs
- Lerndachs: Akademie der Pfade
- Lerndachs: Die Logikmark
- Lerndachs: Kampagne des Wissens

Noch nicht final entschieden.

## Aktueller Kernloop

```text
Gebiet entdecken
→ Gebiet betreten
→ Räume bearbeiten
→ Gegnerdruck kontrollieren
→ Boss freischalten
→ Boss mit mindestens 80 % bestehen
→ Gebiet sichern
→ später befestigen oder meistern
```

## MVP-Lerneinheiten

| Einheit | Zweck |
|---|---|
| Kartenrast | Karteikarten aktiv wiederholen und selbst bewerten |
| Encounter | kurze Multiple-Choice-Runde |
| Rechenrätsel | einfache automatisch bewertbare Rechenaufgaben |
| Fehlerpfad | frühere Fehler erneut lösen und Gegnerdruck senken |
| Bosskampf | gemischte Prüfung zum Sichern eines Gebiets |

## Wichtiges Designprinzip

Jede Lerneinheit soll nach wenigen Minuten eine sichtbare Veränderung im Gebiet auslösen. Sonst fühlt sich das Tool nur wie normales Lernen mit Fantasy-Oberfläche an.


---

## Datei: 01_spielmechaniken.md

# Spielmechaniken

## Hauptprinzip: Gebiete sichern

Der zentrale Fortschritt entsteht nicht über Punkte, sondern über den Zustand von Gebieten auf der Weltkarte.

Ein Gebiet entspricht einem Kapitel aus dem Markdown.

## Gebietszustände

Es gibt zwei Ebenen:

1. Hauptstatus
2. Stabilitätszustand

## Hauptstatus

| Status | Spielbedeutung | Lernbedeutung |
|---|---|---|
| Verschlossen | Ort liegt im Nebel oder ist gesperrt | Voraussetzungen fehlen |
| Entdeckt | Ort ist sichtbar | Kapitel wurde importiert |
| Betreten | Eingang wurde geöffnet | Erste Lernaktion wurde durchgeführt |
| Gesichert | Banner wurde gesetzt | Mini-Boss wurde bestanden |
| Befestigt | Ort ist stabilisiert | Spätere Wiederholung war erfolgreich |
| Gemeistert | Siegel wurde erhalten | Mehrfach stabil, prüfungsnah |

## Stabilitätszustand

Ein Gebiet kann unabhängig vom Hauptstatus stabil oder instabil sein.

Beispiele:

```text
betreten + stabil
betreten + instabil
gesichert + stabil
gesichert + instabil
befestigt + instabil
```

Instabilität entsteht durch hohen Gegnerdruck.

## Freischaltlogik

Die Reihenfolge der Gebiete folgt zunächst der Reihenfolge im Markdown.

Regel für den MVP:

```text
Die ersten 3 Gebiete einer Region sind frei betretbar.
Jedes weitere Gebiet wird freigeschaltet, sobald mindestens 2 der vorherigen 3 Gebiete gesichert sind.
```

Damit bleibt der Einstieg flexibel, aber der Nutzer kann nicht komplett beliebig springen.

## Dungeon-Struktur

Ein Markdown-Kapitel wird ein Gebiet.

Jedes Gebiet enthält einen Hauptdungeon.

Die Unterüberschriften im Markdown werden Räume.

Beispiel:

```text
Gebiet: Aussagenlogik
Dungeon: Ruinen der Aussagenlogik

Räume:
1. Kammer der Wahrheitstabellen
2. Saal der Negation
3. Halle der Konjunktion
4. Gewölbe der Disjunktion
5. Bossraum: Implikationsdrache
```

## Sessiontypen

| Typ | Dauer | Inhalt |
|---|---:|---|
| Schneller Encounter | 2 bis 4 Minuten | 3 Multiple-Choice-Fragen |
| Kartenrast | 3 bis 5 Minuten | 5 Karteikarten mit Selbstbewertung |
| Rechenrätsel | 2 bis 5 Minuten | 1 bis 3 einfache Rechenaufgaben |
| Fehlerpfad | 3 bis 6 Minuten | Wiederholung früherer Fehler |
| Mini-Boss | 5 bis 8 Minuten | 6 bis 10 gemischte Fragen |

## Zentrale Gebietswerte

Jedes Gebiet hat:

```text
main_status:
  verschlossen | entdeckt | betreten | gesichert | befestigt | gemeistert

is_unstable:
  true | false

stability:
  0 bis 5

active_pressure:
  0 bis 3

decay_pressure:
  berechnet aus last_success_at

effective_pressure:
  max(active_pressure, decay_pressure)

last_success_at:
  Datum der letzten erfolgreichen Aktion
```

## Stabilität

Stabilität zeigt, wie gut das Gebiet aktuell beherrscht wird.

| Wert | Bedeutung |
|---:|---|
| 0/5 | kaum begonnen |
| 1/5 | erster Fortschritt |
| 2/5 | Grundlagen erkennbar |
| 3/5 | solide, Boss grundsätzlich erreichbar |
| 4/5 | sehr stabil |
| 5/5 | sehr sicher, wiederholt gefestigt |

## Gegnerdruck

Gegnerdruck zeigt, wie sehr Fehler oder Vergessen ein Gebiet bedrohen.

| Wert | Bedeutung |
|---:|---|
| 0/3 | ruhig |
| 1/3 | erste Unsicherheit |
| 2/3 | gefährlich, Fehlerpfad empfohlen |
| 3/3 | instabil, Bossraum gesperrt |

## Aktiver Gegnerdruck

Aktiver Gegnerdruck entsteht durch falsche Antworten.

```text
active_pressure: 0 bis 3
```

## Zeitdruck

Zeitdruck entsteht durch längere Pause seit der letzten erfolgreichen Aktion.

```text
decay_pressure: 0 bis 3
```

## Effektiver Gegnerdruck

Der sichtbare Gegnerdruck ist:

```text
effective_pressure = max(active_pressure, decay_pressure)
```

Beispiele:

| Aktiver Druck | Zeitdruck | Sichtbarer Gegnerdruck |
|---:|---:|---:|
| 0 | 0 | 0 |
| 1 | 0 | 1 |
| 0 | 2 | 2 |
| 2 | 1 | 2 |
| 1 | 3 | 3 |

Ein Gebiet wird instabil, wenn:

```text
effective_pressure >= 3
```

## Zeitbasierte Gegnerdruck-Regel

Für den MVP:

| Zeit seit letzter erfolgreicher Aktion | Wirkung |
|---|---|
| 0 bis 6 Tage | kein Zeitdruck |
| 7 bis 13 Tage | Zeitdruck 1/3 |
| 14 bis 20 Tage | Zeitdruck 2/3 |
| ab 21 Tage | Zeitdruck 3/3, Gebiet instabil |

Wichtig:

```text
Zeitdruck wird aus last_success_at berechnet und nicht additiv mehrfach erhöht.
```

Dadurch steigt der Druck nicht mehrfach am selben Tag oder bei jedem Öffnen.

## Reduzierung von Gegnerdruck

| Druckart | Wie reduzieren? |
|---|---|
| Aktiver Gegnerdruck | erfolgreiche Stabilisierungsaktion, Fehlerpfad, gute Kartenrast |
| Zeitdruck | erfolgreiche Aktion setzt last_success_at auf heute |

## Ergebnisregeln pro Lerneinheit

### Encounter mit 3 Multiple-Choice-Fragen

| Ergebnis | Wirkung |
|---|---|
| 3/3 richtig | Stabilität +1, aktiver Gegnerdruck -1 |
| 2/3 richtig | Raumfortschritt zählt |
| 1/3 richtig | aktiver Gegnerdruck +1 |
| 0/3 richtig | aktiver Gegnerdruck +2 |

### Kartenrast mit 5 Karteikarten

Bewertung je Karte:

| Rückmeldung | Wert |
|---|---:|
| Gewusst | 1 |
| Unsicher | 0,5 |
| Nicht gewusst | 0 |

Ergebnis:

| Gesamtwert | Wirkung |
|---|---|
| 4 bis 5 Punkte | Stabilität +1, aktiver Gegnerdruck -1 |
| 3 bis 3,5 Punkte | Raumfortschritt zählt |
| unter 3 Punkte | aktiver Gegnerdruck +1 oder Fehlerpfad empfohlen |

### Rechenrätsel

| Ergebnis | Wirkung |
|---|---|
| 100 % korrekt | Stabilität +1 |
| ab 70 % korrekt | Raumfortschritt zählt |
| unter 70 % korrekt | aktiver Gegnerdruck +1 |

### Fehlerpfad

| Ergebnis | Wirkung |
|---|---|
| 3/3 richtig | aktiver Gegnerdruck -1, Stabilität +1 |
| 2/3 richtig | aktiver Gegnerdruck -1 |
| 1/3 richtig | keine Verbesserung |
| 0/3 richtig | Gegnerdruck bleibt, Kartenrast empfohlen |

## Zurückdrängen

Falsche Antworten löschen keinen Fortschritt und sperren keine Kapitel erneut. Stattdessen können Gegner den Nutzer zurückdrängen.

Beispiel:

```text
Der Formelgolem drängt dich aus dem Bossraum zurück.
Der Boss bleibt gesperrt, bis du einen kurzen Trainingsraum bestehst.
```

Bei Gegnerdruck 3/3:

```text
Das Gebiet ist instabil.
Der Bossraum ist gesperrt.
Mindestens eine Stabilisierungsaktion ist nötig.
```

## Boss-Freischaltung

Der Boss wird freigeschaltet, wenn:

```text
- mindestens 3 Räume abgeschlossen sind
- Stabilität mindestens 3/5 beträgt
- effektiver Gegnerdruck kleiner als 3/3 ist
```

## Bosskampf

Der Bosskampf ist eine gemischte Prüfung am Ende eines Gebiets.

Beispiel:

```text
Mini-Boss: Implikationsdrache
Umfang: 6 bis 10 Fragen
Bestehen: mindestens 80 Prozent korrekt
Inhalt:
- Multiple Choice
- Karteikartenabfragen
- einfache Rechenaufgaben, falls vorhanden
```

## Boss-Ergebnis

| Ergebnis | Wirkung |
|---|---|
| ab 80 % | Boss besiegt, Gebiet gesichert |
| 60 bis 79 % | Boss verwundet, aktiver Gegnerdruck +1 |
| unter 60 % | Boss drängt zurück, aktiver Gegnerdruck auf 3/3 |

## Gebiet sichern

MVP-Regel:

```text
Ein Gebiet ist gesichert, wenn:
- der Boss freigeschaltet wurde
- der Bosskampf mit mindestens 80 % bestanden wurde
```

## Raum abschließen

MVP-Regel:

```text
Ein Raum gilt als abgeschlossen, wenn eine erfolgreiche Lerneinheit darin abgeschlossen wurde.
```

Beispiele:

| Raum | Erfolgreiche Einheit | Raum abgeschlossen |
|---|---|---|
| Kammer der Wahrheitstabellen | Encounter 2/3 richtig | ja |
| Gewölbe der Implikation | Kartenrast 4/5 Punkte | ja |
| Formelkammer | Rechenrätsel ab 70 % | ja |

Ein Raum kann später erneut gefährdet oder instabil werden, bleibt aber grundsätzlich abgeschlossen.

## Nach dem Sichern

### Gesichert

Direkt nach bestandenem Boss.

```text
Du hast das Gebiet verstanden und erfolgreich geprüft.
```

### Befestigt

Nach einer späteren erfolgreichen Wiederholung.

Vorschlag:

```text
Gebiet wird befestigt, wenn nach mindestens 1 Tag eine Wiederholungsaktion erfolgreich war.
```

### Gemeistert

Nach mehrfacher Stabilität.

Vorschlag:

```text
Gebiet wird gemeistert, wenn:
- Boss bestanden wurde
- mindestens 2 spätere Wiederholungen erfolgreich waren
- Gegnerdruck bei 0 bleibt
```

## Gegnernamen

Die Gegner sollen fachlich erkennbar und fantasyhaft sein.

Beispiele:

| Thema | Gegner |
|---|---|
| Implikation | Implikationsdrache |
| Wahrheitstabellen | Wahrheitswächter |
| Negation | Schatten der Verneinung |
| Mengenlehre | Mengenmimik |
| Schnittmenge | Schnittwächter |
| Deckungsbeitrag | Fixkostenkoloss |
| Break-even | Schwellenwertgolem |
| ROI | Renditewyrm |
| Elastizität | Nachfragegeist |
| Fehlerhafte Erinnerung | Archivschatten |
| Rechenfehler | Formelgolem |
| Verwechslung | Trugschlusskobold |

## Belohnungen

Keine Coins und kein Leaderboard.

Stattdessen:

| Belohnung | Bedeutung |
|---|---|
| Siegel | Kapitel bestanden |
| Kartenfragment | Neues Gebiet sichtbar |
| Relikt | Wichtiges Konzept gemeistert |
| Titel | Langfristiger Fortschritt |
| Lagerfeuer | Wiederholung geschafft |
| Banner | Gebiet gesichert |

Beispiel:

```text
Du erhältst das Siegel der Wahrheitstabellen.
Die Nebel über „Implikation“ lichten sich.
```


---

## Datei: 02_klassen_und_charakter.md

# Klassen und Charakter

## Grundentscheidung

Klassen sollen im MVP keine eigenen Fragen und keine eigenen Content-Pfade benötigen.

Der Grund: Das Tool wird zunächst allein für das eigene Studium gebaut. Wenn jede Klasse eigene Fragen oder eigene Mechaniken benötigt, steigt der Pflegeaufwand zu stark.

## MVP-Klasse

Start mit einer Klasse:

```text
Wissensinquisitor
```

## Rolle des Wissensinquisitors

Der Wissensinquisitor jagt Denkfehler, deckt Wissenslücken auf und sichert gefährliche Gebiete gegen Vergessen, Trugschluss und Prüfungsdruck.

Diese Klasse passt gut zu:

- Multiple-Choice-Fragen
- Fehlererkennung
- Karteikarten
- einfachen Rechenaufgaben
- Mini-Bossen
- einer ernsten Fantasy-Welt
- Gegnerdruck und Fehlerpfad

## Lerndachs als Begleiter

Der Nutzer ist der Held.

Der Lerndachs ist nicht die Hauptfigur, sondern begleitet den Nutzer als:

- Kartograf
- Archivar
- Coach
- Questgeber
- Hinweisgeber für instabile Gebiete
- Warner vor Archivschatten und Zeitdruck

Beispieltext:

```text
Der Lerndachs markiert auf deiner Karte ein instabiles Gebiet:
„Die Halle der Wahrheitstabellen ist noch nicht gesichert. Drei kurze Encounters reichen vielleicht.“
```

Bei Zeitdruck:

```text
Der Lerndachs kratzt über eine alte Notiz:
„Hier warst du länger nicht. Ein Archivschatten liegt über dem Gebiet.“
```

## Klassenwechsel

Ein späterer Klassenwechsel soll möglich sein.

Wichtig:

- Kein Fortschritt geht verloren.
- Gesicherte Gebiete bleiben gesichert.
- Fragenpool bleibt erhalten.
- Gegnerdruck, Stabilität und Wiederholungsverlauf bleiben erhalten.
- Nur Darstellung, Titel und empfohlene Aktionen ändern sich.
- Spätere Klassenboni können neu gesetzt werden.

Besserer Begriff als „Klassenwechsel“:

- Pfad wechseln
- Spezialisierung ändern
- Rolle wechseln
- Ausrichtung ändern

## Spätere Klassen

Diese Klassen können später ergänzt werden, ohne eigene Fragen vorbereiten zu müssen.

| Klasse | Fokus | Wirkung ohne eigenen Content |
|---|---|---|
| Gelehrter | Theorie und Begriffe | Karteikarten werden prominenter vorgeschlagen |
| Alchemist | Formeln und Rechenaufgaben | Rechenrätsel werden prominenter vorgeschlagen |
| Taktiker | Multiple Choice und Prüfungsstrategie | Kurze Quiz-Encounters werden prominenter vorgeschlagen |
| Chronist | Wiederholung und Langzeitwissen | Wiederholungen und Zeitdruck werden stärker betont |
| Kartograf | Übersicht und Weltkarte | Freie Erkundung wird stärker betont |
| Wissensinquisitor | Fehler und Lücken | Fehlerpfade und instabile Gebiete werden stärker betont |

## Wichtiges Designprinzip

Alle Klassen verwenden denselben Fragenpool.

Die Klasse verändert zunächst nur:

- Darstellung
- Questtexte
- empfohlene Aktionen
- Titel
- Atmosphäre

Keine XP-Boni, keine Schadenswerte und kein Balancing im MVP.


---

## Datei: 03_markdown_standard.md

# Markdown-Standard für den Import

## Ziel

Markdown bleibt ein normal lesbares Lernskript. Zusätzlich können optionale Spiel- und Fragenblöcke eingebettet werden.

Das Tool erzeugt daraus:

- Regionen
- Gebiete
- Dungeonräume
- Karteikarten
- Multiple-Choice-Fragen
- einfache Rechenaufgaben
- Bosse und Gegnernamen

## Grundstruktur

```markdown
# Modul / Region

## Kapitel / Gebiet

### Abschnitt / Dungeonraum

Lerninhalt...

```card
...
```

```question
...
```
```

## Mapping

| Markdown | Spielwelt |
|---|---|
| `#` | Region |
| `##` | Gebiet |
| `###` | Raum im Dungeon |
| Lerntext | Wissensinhalt |
| `card`-Block | Karteikarte / Archivfragment |
| `question type: multiple_choice` | Encounter |
| `question type: calculation` | Rechenrätsel |
| Spielmetadaten | optionale Namen, Gegner, Bosse |

## YAML-Kopfdaten

Optional am Anfang einer Markdown-Datei:

```markdown
---
title: Wirtschaftsmathematik
game_region: Die Logikmark
unlock_mode: first_three_then_previous_two
default_boss_threshold: 0.8
decay_mode: simple_7_14_21
---
```

| Feld | Bedeutung |
|---|---|
| `title` | offizieller Modultitel |
| `game_region` | Name auf der Weltkarte |
| `unlock_mode` | Freischaltregel |
| `default_boss_threshold` | Standardgrenze für Bosskämpfe, z. B. 0.8 |
| `decay_mode` | Regel für zeitbasierten Gegnerdruck |

Wenn `game_region` fehlt, verwendet das Tool den normalen Titel.

## Gebiet mit Spielmetadaten

```markdown
## Aussagenlogik

```game
type: area
name: Ruinen der Aussagenlogik
boss: Implikationsdrache
recommended_level: 1
boss_threshold: 0.8
```

Die Aussagenlogik untersucht Aussagen, die eindeutig wahr oder falsch sein können.
```

Wenn der `game`-Block fehlt, erzeugt das Tool automatisch Namen.

Beispiel:

```text
Gebiet: Aussagenlogik
Dungeon: Dungeon der Aussagenlogik
Boss: Wächter der Aussagenlogik
Bossgrenze: 80 %
```

## Raum mit Spielmetadaten

```markdown
### Wahrheitstabellen

```game
type: room
name: Kammer der Wahrheitstabellen
encounter: Wahrheitswächter
preferred_unit: encounter
```

Eine Wahrheitstabelle zeigt für alle möglichen Wahrheitswerte einer Aussageverknüpfung das Ergebnis.
```

Wenn der Block fehlt:

```text
Raum: Wahrheitstabellen
Gegner: Nebelwächter
```

## Multiple-Choice-Frage

```markdown
```question
type: multiple_choice
id: aussagenlogik-mc-001
status: active
difficulty: 1
question: Welche Aussage zur Implikation A → B ist korrekt?
options:
  A: Sie ist nur wahr, wenn A und B wahr sind.
  B: Sie ist falsch, wenn A wahr und B falsch ist.
  C: Sie ist falsch, wenn A falsch und B wahr ist.
  D: Sie ist immer falsch.
answer: B
```
```

## Karteikarte

```markdown
```card
id: aussagenlogik-card-001
status: active
front: Was ist eine Aussage in der Aussagenlogik?
back: Eine Aussage ist ein Satz, dem eindeutig der Wahrheitswert wahr oder falsch zugeordnet werden kann.
```
```

Karteikarten werden nicht automatisch als richtig oder falsch bewertet. Der Nutzer gibt nach dem Aufdecken Rückmeldung:

```text
Gewusst
Unsicher
Nicht gewusst
```

Diese Rückmeldung beeinflusst Stabilität und Gegnerdruck.

## Einfache Rechenaufgabe

```markdown
```question
type: calculation
id: bwl-calc-001
status: active
difficulty: 1
question: Ein Produkt kostet 100 €. Der Gewinn beträgt 25 €. Wie hoch ist die Umsatzrentabilität in Prozent?
answer: 25
unit: %
tolerance: 0.5
```
```

## Fehlerpfad

Der Fehlerpfad entsteht nicht direkt aus Markdown, sondern aus dem Antwortverlauf.

Das Tool speichert falsch beantwortete oder unsichere Fragen und kann daraus eine Lerneinheit bilden:

```text
3 frühere Fehler aus dem Gebiet erneut lösen
```

## Statuswerte für Fragen

| Status | Bedeutung |
|---|---|
| `draft` | automatisch erzeugt, noch nicht geprüft |
| `active` | im Spiel nutzbar |
| `disabled` | nicht verwenden |
| `needs_review` | fehlerhaft oder unsicher |

## Pflichtfelder

### Multiple Choice

```text
type
question
options
answer
```

### Karteikarte

```text
front
back
```

### Rechenaufgabe

```text
type
question
answer
```

## Optionale Felder

| Feld | Nutzen |
|---|---|
| `id` | stabile Referenz für Fortschritt und Verlauf |
| `status` | Entwurf, aktiv, deaktiviert |
| `difficulty` | spätere Steuerung von Bosskämpfen |
| `tags` | Themenfilter |
| `source` | Herkunft im Markdown |
| `hint` | späterer Hinweis |
| `explanation` | spätere Erklärung nach Antwort |
| `tolerance` | Toleranz bei Rechenfragen |
| `unit` | Einheit bei Rechenfragen |

## Importlogik

```text
1. Markdown auswählen
2. Überschriften erkennen
3. Region, Gebiete und Räume erzeugen
4. Spielmetadaten erkennen
5. Frageblöcke erkennen
6. Karteikarten erkennen
7. Rechenaufgaben erkennen
8. Import-Vorschau anzeigen
9. Nutzer bestätigt
10. Inhalte werden in SQLite übernommen
```

## Speicherprinzip

| Datenart | Quelle |
|---|---|
| Kapitelstruktur | aus Markdown importiert |
| Fragen | aus Markdown importiert oder manuell erstellt |
| Karteikarten | aus Markdown importiert oder manuell erstellt |
| Spielstatus | SQLite |
| Stabilität | SQLite |
| Aktiver Gegnerdruck | SQLite |
| Zeitdruck | aus `last_success_at` berechnet |
| Antwortverlauf | SQLite |
| Freischaltungen | SQLite |

Der Spielfortschritt sollte nicht direkt im Markdown gespeichert werden.


---

## Datei: 04_ui_und_optik.md

# UI und Optik

## Stilrichtung

Ernste Fantasy-Lernkarte mit dunkler Akademie-Atmosphäre.

Der Stil darf spielerisch sein, aber nicht albern. Er soll eher nach alter Karte, vergessenen Archiven, Ruinen, Dungeons, Siegeln und Prüfungsfestungen wirken.

## Optische Leitplanken

| Element | Stil |
|---|---|
| Hintergrund | Pergament, dunkle Karte, Stein, Archiv |
| Kartenorte | Ruinen, Türme, Minen, Archive, Brücken |
| UI | klar, reduziert, nicht überladen |
| Icons | Siegel, Banner, Schloss, Lagerfeuer, Schriftrolle |
| Gegner | zunächst Name und Icon, keine Animation nötig |
| Farben | gedeckt und statusbezogen |
| Humor | sparsam über Namen und Texte |

## MVP vermeiden

Nicht im MVP:

- voll animierte Kämpfe
- Avatar-Editor
- komplexes Inventar
- viele Charakterwerte
- große Open-World-Karte
- zufällige Gegnergrafiken
- Leaderboard
- Münzen
- XP-Grinding

## Hauptansichten

### 1. Weltkarte

Die Weltkarte ist die zentrale Übersicht.

MVP-Darstellung kann zunächst stilisiert sein.

Beispiel:

```text
Die Logikmark

[Ruinen der Aussagenlogik] ── [Mengenhain] ── [Formelminen]
        gesichert              betreten          verschlossen

[Turm der Funktionen] ── [Prüfungsfestung]
      verschlossen          verschlossen
```

## Statusdarstellung auf der Karte

| Status | Optische Darstellung |
|---|---|
| Verschlossen | Nebel, Schloss-Symbol |
| Entdeckt | sichtbar, aber dunkel |
| Betreten | Eingang leuchtet schwach |
| Instabil | rote Risse, Warnsymbol, Gegnerdruck |
| Gesichert | Banner gesetzt |
| Befestigt | Mauern, Schild |
| Gemeistert | Siegel, Boss-Trophäe |

## Gegnerdruck-Anzeige

Der sichtbare Gegnerdruck sollte direkt auf Karte und Gebietsseite erkennbar sein.

Beispiel:

```text
Gegnerdruck: 2/3
Quelle: Archivschatten
```

Oder:

```text
Gegnerdruck: 3/3
Zustand: Instabil
Bossraum gesperrt
```

Unterscheidung der Ursache:

| Ursache | Darstellung |
|---|---|
| Fehler | Trugschluss, Formelgolem, falsche Antwort |
| Zeit | Archivschatten, Nebel des Vergessens |
| Beide | Gegnerdruck zeigt höchste Stufe |

### 2. Gebietsansicht

Beispiel:

```text
Ruinen der Aussagenlogik

Status: Betreten
Zustand: Instabil
Stabilität: 2/5
Aktiver Gegnerdruck: 1/3
Zeitdruck: 3/3
Sichtbarer Gegnerdruck: 3/3
Boss: Implikationsdrache

Räume:
[✓] Kammer der Wahrheitstabellen
[!] Halle der Operatoren
[ ] Gewölbe der Implikation
[🔒] Bossraum
```

Mögliche Aktionen:

```text
- Kurzer Encounter
- Kartenrast
- Rechenrätsel
- Fehlerpfad verfolgen
- Boss herausfordern
```

### 3. Dungeon-/Encounter-Ansicht

Fokussierte Ansicht für kurze Sessions.

Beispiel:

```text
Encounter: Wahrheitswächter

Frage 1 von 3

Welche Aussage zur Implikation A → B ist korrekt?

[ A ] ...
[ B ] ...
[ C ] ...
[ D ] ...
```

Nach richtiger Antwort:

```text
Richtig.

Der Wahrheitswächter verliert an Einfluss.
Fortschritt im Raum: 2/3
```

Nach falscher Antwort:

```text
Falsch.

Der Trugschlusswächter drängt dich zurück.
Gegnerdruck: 2/3 → 3/3

Empfehlung:
Kartenrast in diesem Raum starten.
```

### 4. Kartenrast-Ansicht

```text
Kartenrast: Archivfragmente

Karte 2 von 5

Vorderseite:
Wann ist eine Implikation A → B falsch?

[ Rückseite anzeigen ]
```

Nach Aufdecken:

```text
Rückseite:
Eine Implikation A → B ist genau dann falsch, wenn A wahr und B falsch ist.

Wusstest du es?

[ Gewusst ] [ Unsicher ] [ Nicht gewusst ]
```

### 5. Bosskampf-Ansicht

```text
Bosskampf: Implikationsdrache

Ziel:
Erreiche mindestens 80 %.

Frage 1 von 8
```

Nach Abschluss:

```text
Ergebnis:
7 von 8 richtig
87,5 %

Der Implikationsdrache ist besiegt.
Gebiet gesichert.
```

### 6. Startseite

Beispiel:

```text
Willkommen zurück, Wissensinquisitor.

Aktuelles Ziel:
Sichere die Ruinen der Aussagenlogik.

Empfohlene Aktion:
Fehlerpfad im Gewölbe der Implikation.

Grund:
Gegnerdruck ist 2/3.

Weltstatus:
2 Gebiete gesichert
1 Gebiet instabil
3 Gebiete verschlossen
```

## Navigation

Mögliche Hauptnavigation:

```text
Weltkarte | Aktuelles Gebiet | Archiv | Fehlerpfad | Charakter
```

## Optische Priorität

Für den MVP reicht eine gute Kartenmetapher.

Priorität:

1. Status der Gebiete klar sichtbar
2. Gegnerdruck und Ursache verständlich darstellen
3. Nächste sinnvolle Aktion klar sichtbar
4. Kurze Sessions leicht startbar
5. Fantasy-Atmosphäre über Namen, Icons und Texte


---

## Datei: 05_beispiel_markdown_import.md

---
title: Wirtschaftsmathematik
game_region: Die Logikmark
unlock_mode: first_three_then_previous_two
default_boss_threshold: 0.8
decay_mode: simple_7_14_21
---

# Wirtschaftsmathematik

Dieses Modul behandelt Grundlagen der Logik, Mengenlehre und einfacher mathematischer Verfahren.

## Aussagenlogik

```game
type: area
name: Ruinen der Aussagenlogik
boss: Implikationsdrache
recommended_level: 1
boss_threshold: 0.8
```

Die Aussagenlogik untersucht Aussagen, denen eindeutig der Wahrheitswert wahr oder falsch zugeordnet werden kann.

### Wahrheitstabellen

```game
type: room
name: Kammer der Wahrheitstabellen
encounter: Wahrheitswächter
preferred_unit: encounter
```

Eine Wahrheitstabelle zeigt für alle möglichen Wahrheitswerte einer Aussageverknüpfung das Ergebnis.

```card
id: aussagenlogik-card-001
status: active
front: Was ist eine Aussage in der Aussagenlogik?
back: Eine Aussage ist ein Satz, dem eindeutig der Wahrheitswert wahr oder falsch zugeordnet werden kann.
```

```question
type: multiple_choice
id: aussagenlogik-mc-001
status: active
difficulty: 1
question: Welche Aussage über Wahrheitstabellen ist korrekt?
options:
  A: Wahrheitstabellen zeigen nur wahre Aussagen.
  B: Wahrheitstabellen zeigen alle möglichen Kombinationen von Wahrheitswerten.
  C: Wahrheitstabellen sind nur für Rechenaufgaben geeignet.
  D: Wahrheitstabellen enthalten keine logischen Operatoren.
answer: B
```

### Implikation

```game
type: room
name: Gewölbe der Implikation
encounter: Trugschlusskobold
preferred_unit: encounter
```

Die Implikation A → B ist nur dann falsch, wenn A wahr und B falsch ist.

```card
id: aussagenlogik-card-002
status: active
front: Wann ist eine Implikation A → B falsch?
back: Eine Implikation A → B ist genau dann falsch, wenn A wahr und B falsch ist.
```

```question
type: multiple_choice
id: aussagenlogik-mc-002
status: active
difficulty: 1
question: Welche Aussage zur Implikation A → B ist korrekt?
options:
  A: Sie ist nur wahr, wenn A und B wahr sind.
  B: Sie ist falsch, wenn A wahr und B falsch ist.
  C: Sie ist falsch, wenn A falsch und B wahr ist.
  D: Sie ist immer falsch.
answer: B
```

## Betriebswirtschaftliche Kennzahlen

```game
type: area
name: Hallen der Kennzahlen
boss: Renditewyrm
recommended_level: 1
boss_threshold: 0.8
```

Betriebswirtschaftliche Kennzahlen helfen dabei, wirtschaftliche Sachverhalte messbar und vergleichbar zu machen.

### Umsatzrentabilität

```game
type: room
name: Kammer der Rendite
encounter: Renditewyrm
preferred_unit: calculation
```

Die Umsatzrentabilität zeigt, wie viel Gewinn im Verhältnis zum Umsatz erzielt wurde.

```card
id: bwl-card-001
status: active
front: Was misst die Umsatzrentabilität?
back: Die Umsatzrentabilität misst den Gewinn im Verhältnis zum Umsatz.
```

```question
type: calculation
id: bwl-calc-001
status: active
difficulty: 1
question: Ein Produkt erzielt 25 € Gewinn bei 100 € Umsatz. Wie hoch ist die Umsatzrentabilität in Prozent?
answer: 25
unit: %
tolerance: 0.5
```


---

## Datei: 06_offene_punkte.md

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


---

## Datei: 07_lerneinheiten.md

# Lerneinheiten

## Ziel

Eine Lerneinheit ist eine kurze, abgeschlossene Aktion in einem Gebiet.

Nicht:

```text
Ich lerne jetzt das ganze Kapitel.
```

Sondern:

```text
Ich betrete einen Raum, löse eine kleine Herausforderung und sehe direkt, was sich im Gebiet verändert.
```

Jede Lerneinheit soll 2 bis 8 Minuten dauern.

## Einheitlicher Ablauf

Jede Lerneinheit folgt demselben Grundmuster:

```text
1. Einstieg
2. Ziel anzeigen
3. Aufgaben bearbeiten
4. Direktes Feedback erhalten
5. Ergebnis auswerten
6. Gebiet aktualisieren
7. Nächste Aktion empfehlen
```

## Einstieg

Das Tool zeigt kurz, wo der Nutzer ist und warum diese Einheit sinnvoll ist.

Beispiel:

```text
Gebiet: Ruinen der Aussagenlogik
Raum: Gewölbe der Implikation
Gegner: Trugschlusskobold

Ziel:
Bestehe diesen Encounter, um den Raum zu stabilisieren.
```

Bei Gegnerdruck:

```text
Der Trugschlusskobold hat an Einfluss gewonnen.
Eine erfolgreiche Runde senkt den Gegnerdruck.
```

Bei Zeitdruck:

```text
Ein Archivschatten liegt über diesem Gebiet.
Eine kurze Wiederholung kann den Nebel vertreiben.
```

## Ziel der Einheit

| Einheit | Ziel |
|---|---|
| Kartenrast | 5 Karten wiederholen |
| Encounter | 3 Multiple-Choice-Fragen beantworten |
| Rechenrätsel | 1 bis 3 Aufgaben lösen |
| Fehlerpfad | 3 frühere Fehler erneut lösen |
| Bosskampf | gemischte Prüfung mit mindestens 80 % bestehen |

## Ergebnis-Kategorien

Jede Lerneinheit endet in einer Kategorie.

| Ergebnis | Bedeutung | Wirkung |
|---|---|---|
| Triumph | sehr gut | Stabilität +1, Druck -1 |
| Erfolg | ausreichend | Raumfortschritt zählt |
| Rückschlag | schwach | Gegnerdruck +1 |
| Zurückgedrängt | sehr schwach | Gegnerdruck stark erhöht, Gebiet kann instabil werden |

## Lerneinheit: Kartenrast

Die Kartenrast ist die ruhigste Aktion. Sie soll Wissen auffrischen und Zeitdruck reduzieren.

### Ablauf

```text
1. 5 Karteikarten aus Raum oder Gebiet auswählen
2. Vorderseite zeigen
3. Nutzer denkt kurz nach
4. Rückseite anzeigen
5. Nutzer bewertet:
   Gewusst
   Unsicher
   Nicht gewusst
6. Nach 5 Karten Ergebnis berechnen
```

### Bewertung

| Bewertung | Wert |
|---|---:|
| Gewusst | 1 |
| Unsicher | 0,5 |
| Nicht gewusst | 0 |

Bei 5 Karten sind maximal 5 Punkte möglich.

### Ergebnisregel

| Ergebnis | Kategorie | Wirkung |
|---|---|---|
| 4 bis 5 Punkte | Triumph | Stabilität +1, aktiver Gegnerdruck -1 |
| 3 bis 3,5 Punkte | Erfolg | Raumfortschritt zählt |
| unter 3 Punkte | Rückschlag | aktiver Gegnerdruck +1 oder Fehlerpfad empfohlen |

### Beispiel

```text
Kartenrast abgeschlossen

5 Archivfragmente geprüft:
3 gewusst
1 unsicher
1 nicht gewusst

Ergebnis:
3,5 von 5

Kategorie:
Erfolg

Wirkung:
Raumfortschritt erhöht
Keine Änderung am Gegnerdruck
```

## Lerneinheit: Kurzer Encounter

Der Encounter ist die Standardaktion für Multiple Choice.

### Ablauf

```text
1. 3 Fragen aus dem aktuellen Raum auswählen
2. Fragen nacheinander beantworten
3. Jede Antwort direkt prüfen
4. Ergebnis auswerten
5. Raum und Gebiet aktualisieren
```

### Ergebnisregel bei 3 Fragen

| Ergebnis | Kategorie | Wirkung |
|---|---|---|
| 3/3 richtig | Triumph | Stabilität +1, aktiver Gegnerdruck -1 |
| 2/3 richtig | Erfolg | Raumfortschritt zählt |
| 1/3 richtig | Rückschlag | aktiver Gegnerdruck +1 |
| 0/3 richtig | Zurückgedrängt | aktiver Gegnerdruck +2 |

### Beispiel

```text
Encounter: Trugschlusskobold

Frage 1 von 3
Welche Aussage zur Implikation A → B ist korrekt?
```

Nach Abschluss:

```text
Encounter bestanden

Ergebnis:
2 von 3 richtig

Kategorie:
Erfolg

Wirkung:
Der Raum „Gewölbe der Implikation“ zählt als bearbeitet.
```

## Lerneinheit: Rechenrätsel

Rechenrätsel sollten selten und klar sein, damit sie nicht zu viel Eingabeaufwand erzeugen.

### Ablauf

```text
1. 1 bis 3 Rechenaufgaben auswählen
2. Antwort als Zahl eingeben
3. Einheit optional prüfen
4. Toleranz anwenden
5. Ergebnis berechnen
```

### Rechenfrage benötigt

```text
answer
unit
tolerance
```

Beispiel:

```text
answer: 25
unit: %
tolerance: 0.5
```

Akzeptiert werden dann zum Beispiel:

```text
25
25 %
25,0
24,5
25.5
```

### Ergebnisregel

| Ergebnis | Kategorie | Wirkung |
|---|---|---|
| 100 % korrekt | Triumph | Stabilität +1 |
| ab 70 % korrekt | Erfolg | Raumfortschritt zählt |
| unter 70 % korrekt | Rückschlag | aktiver Gegnerdruck +1 |

## Lerneinheit: Fehlerpfad

Der Fehlerpfad ist wichtig, weil falsche Antworten nicht einfach verpuffen.

### Wann wird er empfohlen?

| Situation | Empfehlung |
|---|---|
| Gegnerdruck 2/3 | Fehlerpfad empfohlen |
| Gegnerdruck 3/3 | Fehlerpfad oder Kartenrast erforderlich |
| Boss knapp nicht bestanden | Fehlerpfad empfohlen |
| wiederholt falsche Frage | Fehlerpfad empfohlen |

### Ablauf

```text
1. 3 frühere Fehler aus dem Gebiet auswählen
2. Fragen erneut stellen
3. Direkt prüfen
4. Bei Erfolg Gegnerdruck senken
```

### Ergebnisregel

| Ergebnis | Kategorie | Wirkung |
|---|---|---|
| 3/3 richtig | Triumph | aktiver Gegnerdruck -1, Stabilität +1 |
| 2/3 richtig | Erfolg | aktiver Gegnerdruck -1 |
| 1/3 richtig | Rückschlag | keine Verbesserung |
| 0/3 richtig | Zurückgedrängt | Gegnerdruck bleibt, Kartenrast empfohlen |

### Beispiel

```text
Fehlerpfad: Spuren alter Irrtümer

Du stellst dich 3 früheren Fehlern aus dem Gewölbe der Implikation.
```

Nach Erfolg:

```text
Fehlerpfad bestanden

Gegnerdruck: 3/3 → 2/3
Der Bossraum ist wieder erreichbar, sobald die übrigen Voraussetzungen erfüllt sind.
```

## Lerneinheit: Bosskampf

Der Bosskampf ist der Abschluss eines Gebiets.

### Voraussetzungen

```text
Boss wird freigeschaltet, wenn:
- 3 Räume abgeschlossen sind
- Stabilität mindestens 3/5 beträgt
- effektiver Gegnerdruck kleiner als 3/3 ist
```

### Ablauf

```text
1. Boss vorstellen
2. 6 bis 10 gemischte Fragen auswählen
3. Fragen nacheinander beantworten
4. Ergebnis in Prozent berechnen
5. Ab 80 Prozent Gebiet sichern
```

### Fragenmix

Für den MVP:

| Fragetyp | Anteil |
|---|---:|
| Multiple Choice | ca. 70 % |
| Karteikartenabfrage | ca. 20 % |
| Rechenaufgaben | ca. 10 %, falls vorhanden |

Bei 10 Fragen:

```text
7 Multiple Choice
2 Karteikarten
1 Rechenaufgabe
```

Bei Gebieten ohne Rechenfragen:

```text
8 Multiple Choice
2 Karteikarten
```

### Ergebnisregel

| Ergebnis | Kategorie | Wirkung |
|---|---|---|
| ab 80 % | Triumph | Boss besiegt, Gebiet gesichert |
| 60 bis 79 % | Rückschlag | Boss verwundet, aktiver Gegnerdruck +1 |
| unter 60 % | Zurückgedrängt | Boss drängt zurück, aktiver Gegnerdruck auf 3/3 |

## Auswahl der nächsten Lerneinheit

Das Tool sollte immer eine empfohlene Aktion anzeigen.

### Entscheidungslogik

```text
Wenn Gegnerdruck 3/3:
  Fehlerpfad oder Kartenrast empfehlen

Wenn Gegnerdruck 2/3:
  Fehlerpfad empfehlen

Wenn Zeitdruck vorhanden:
  Kartenrast oder Wiederholung empfehlen

Wenn weniger als 3 Räume abgeschlossen:
  nächsten offenen Raum empfehlen

Wenn Stabilität unter 3/5:
  Encounter oder Kartenrast empfehlen

Wenn Boss freigeschaltet:
  Bosskampf empfehlen

Wenn Gebiet gesichert:
  nächstes Gebiet oder Wiederholung empfehlen
```

### Beispiel

```text
Empfohlene Aktion:
Fehlerpfad im Gewölbe der Implikation

Grund:
Gegnerdruck ist 2/3.
Eine erfolgreiche Runde kann den Druck senken.
```

## Interner Ablauf einer Lerneinheit

```text
1. Gebiet und Raum bestimmen
2. Lerneinheitstyp wählen
3. passende Inhalte auswählen
4. Aufgaben anzeigen
5. Antworten erfassen
6. Ergebnis berechnen
7. Stabilität aktualisieren
8. aktiven Gegnerdruck aktualisieren
9. last_success_at aktualisieren, falls erfolgreich
10. Raumfortschritt aktualisieren
11. Boss-Freischaltung prüfen
12. Folgeempfehlung anzeigen
```

## Vollständiges Beispiel

### Start

```text
Ruinen der Aussagenlogik
Gewölbe der Implikation

Gegner:
Trugschlusskobold

Ziel:
Beantworte mindestens 2 von 3 Fragen richtig.
```

### Ergebnis

```text
Encounter abgeschlossen

Ergebnis:
3 von 3 richtig

Kategorie:
Triumph

Wirkung:
Stabilität: 2/5 → 3/5
Gegnerdruck: 1/3 → 0/3
Raum abgeschlossen: Gewölbe der Implikation

Neue Lage:
Der Bossraum ist fast erreichbar.
Noch 1 Raum muss abgeschlossen werden.
```

## Kernaussage

Jede Lerneinheit muss nach wenigen Minuten eine sichtbare Veränderung im Gebiet auslösen.
