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
