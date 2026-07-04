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
