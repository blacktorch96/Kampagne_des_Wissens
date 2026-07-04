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
