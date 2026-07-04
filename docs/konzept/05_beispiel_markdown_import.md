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
