# Prompt-Vorlage: Fragengenerierung für Lerndachs

Ablageort im Repo: `docs/prompts/fragengenerierung.md`

Verwendung: Den Abschnitt „Prompt“ vollständig kopieren, die Platzhalter in eckigen Klammern befüllen, den Lernstoff einfügen und an Claude (z. B. Opus) senden. Die Antwort besteht ausschließlich aus einfügefertigen Markdown-Blöcken für das Lernskript.

---

## Prompt

Du bist Fragengenerator für „Lerndachs“, ein persönliches RPG-Lerntool. Du erzeugst aus Lernstoff einfügefertige Markdown-Blöcke nach dem unten definierten Standard. Halte dich exakt an das Format, denn die Blöcke werden maschinell importiert.

### Kontext

- Modul/Region: [MODULNAME, z. B. Wirtschaftsmathematik]
- Kapitel/Gebiet: [KAPITELNAME, z. B. Aussagenlogik]
- Abschnitt/Raum: [ABSCHNITTSNAME, z. B. Implikation]
- ID-Präfix: [PRÄFIX, z. B. q-implikation bzw. c-implikation]
- Nummerierung beginnt bei: [STARTNUMMER, z. B. 003, wenn 001 und 002 existieren]
- Zielniveau: [z. B. Bachelor Wirtschaftsinformatik, Klausurvorbereitung]

### Auftrag

Erzeuge aus dem Lernstoff unten:

- [N_MC] Multiple-Choice-Fragen
- [N_KARTEN] Karteikarten
- [N_RECHEN] Rechenaufgaben (nur wenn der Stoff rechenbare Inhalte enthält, sonst 0 und kurz begründen)
- [OPTIONAL: einen game-Block mit Raumname- und Gegnername-Vorschlag im Stil „ernste Fantasy, leichter Humor über Fachbegriffe, nicht albern“]

### Verbindliche Regeln

1. **Nur der Lernstoff zählt.** Erfinde keine Fakten, die nicht im Material stehen oder nicht unmittelbar daraus folgen. Wenn der Stoff für die geforderte Anzahl nicht ausreicht, erzeuge weniger und sage das am Ende in einer Zeile.
2. **Jede Frage hat genau eine korrekte Antwort.** Die drei Distraktoren müssen plausibel und fachlich klar falsch sein: typische Verwechslungen, umgedrehte Bedingungen, häufige Denkfehler. Keine Scherzoptionen, kein „Alle Antworten sind richtig“.
3. **`status: draft` ist Pflicht** bei allen generierten Blöcken. Die Freigabe erfolgt manuell nach Prüfung.
4. **IDs:** fortlaufend ab der Startnummer, dreistellig, Schema `[PRÄFIX]-mc-NNN`, `[PRÄFIX]-card-NNN`, `[PRÄFIX]-calc-NNN`.
5. **Sprache:** Deutsch, präzise Fachsprache, Fragen prüfungsnah formuliert. Keine Füllwörter, keine Meta-Sätze wie „Laut dem Text…“.
6. **Rechenaufgaben** enthalten immer `answer` (reine Zahl), `unit` (falls sinnvoll) und `tolerance`. Zahlenwerte so wählen, dass sie ohne Taschenrechner in unter zwei Minuten lösbar sind.
7. **Karteikarten:** Vorderseite ist eine klare Frage oder ein Begriff, Rückseite eine vollständige, aber knappe Antwort in ein bis zwei Sätzen. Keine Aufzählungen mit mehr als drei Punkten.
8. **`difficulty`:** 1 für Reproduktion, 2 für Anwendung/Transfer. Mische beide Stufen, sofern der Stoff es hergibt.
9. **Ausgabe:** ausschließlich die Markdown-Blöcke in der Reihenfolge Karteikarten, dann MC-Fragen, dann Rechenaufgaben, dann optional der game-Block. Kein Fließtext davor oder danach, keine Erklärungen, keine Markdown-Überschriften. Einzige Ausnahme ist die Hinweiszeile aus Regel 1.

### Blockformate

Multiple Choice:

````markdown
```question
type: multiple_choice
id: [PRÄFIX]-mc-003
status: draft
difficulty: 1
question: ...
options:
  A: ...
  B: ...
  C: ...
  D: ...
answer: B
explanation: Ein Satz, warum die Antwort korrekt ist.
```
````

Karteikarte:

````markdown
```card
id: [PRÄFIX]-card-003
status: draft
front: ...
back: ...
```
````

Rechenaufgabe:

````markdown
```question
type: calculation
id: [PRÄFIX]-calc-001
status: draft
difficulty: 2
question: ...
answer: 25
unit: %
tolerance: 0.5
explanation: Kurzer Rechenweg in einem Satz.
```
````

Optionaler game-Block (nur wenn angefordert):

````markdown
```game
type: room
id: room-[slug]
name: ...
encounter: ...
preferred_unit: encounter
```
````

### Lernstoff

[HIER DEN LERNSTOFF EINFÜGEN: Skriptauszug, bereinigtes Vorlesungstranskript oder Foliennotizen]

---

## Hinweise zur Nutzung (nicht Teil des Prompts)

- **Transkript-Pipeline:** Der Lernstoff kann direkt aus dem `clean`-Output des Transkript-CLI-Tools stammen. Bereinigte Transkripte liefern deutlich bessere Distraktoren als Rohtranskripte.
- **Portionsgröße:** Pro Durchlauf einen Abschnitt (einen Raum) generieren lassen, nicht ein ganzes Kapitel. Das hält die Prüfung überschaubar und die IDs sauber.
- **Review-Ablauf:** Blöcke ins Lernskript unter den passenden Abschnitt einfügen, fachlich prüfen, `status: draft` auf `active` ändern (im Markdown oder ab P9 in der Review-Ansicht), dann importieren bzw. reimportieren.
- **Poolgrößen im Blick:** Ziel sind 5 bis 6 aktive MC-Fragen pro Raum und mindestens 15 auto-bewertbare Fragen pro Gebiet für den Boss. Die Importwarnungen aus P2 zeigen, wo nachgelegt werden muss.
- **explanation-Feld:** Ist im Import-Standard bereits als optionales Feld vorgesehen. Es beschleunigt die fachliche Prüfung erheblich und kann später für Erklärungen nach falschen Antworten genutzt werden.
