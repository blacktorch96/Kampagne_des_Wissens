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
