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
