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
