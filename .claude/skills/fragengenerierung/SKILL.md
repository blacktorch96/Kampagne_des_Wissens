---
name: fragengenerierung
description: Wandelt Lernstoff (Skript, Transkript, Notizen) in ein vollständiges, direkt importierbares Wissensmark-Markdown-Dokument mit Gebieten, Räumen, Fragen und Karteikarten um. Nutzen, wenn der Nutzer Fragen/Karten aus Lernmaterial generieren möchte.
---

# Fragengenerierung für Wissensmark

Erzeuge aus übergebenem Lernstoff ein vollständiges Import-Dokument nach der verbindlichen Vorlage in `docs/prompts/fragengenerierung.md`.

## Ablauf

1. **Vorlage lesen:** `docs/prompts/fragengenerierung.md` — der Abschnitt „Prompt" (Dokumentstruktur, verbindliche Regeln, Blockformate) gilt wörtlich. Kernpunkte: genau eine H1 (Region), H2-Gebiete mit `type: area`-game-Block (inkl. `boss`), H3-Räume mit `type: room`-game-Block, der **gesamte** Lernstoff in **Originalreihenfolge**, `status: draft` überall, niemals `unit: null`.
2. **Kontext klären:** Falls der Nutzer sie nicht mitgeliefert hat, erfrage Modul-/Regionsname, ID-Präfix und Startnummer. Die Startnummer prüfen: falls unter `data/markdown/` schon eine Datei mit diesem Präfix existiert, deren höchste ID-Nummern ermitteln und fortsetzen statt bei 001 zu beginnen.
3. **Lernstoff einlesen:** Vom Nutzer als Dateipfad oder direkt als Text. Bei sehr großem Material trotzdem vollständig durchgehen — Regel 1 der Vorlage verlangt lückenlose Abdeckung in Materialreihenfolge.
4. **Dokument erzeugen** und als `data/markdown/wissensmark_[PRÄFIX].md` speichern (UTF-8 ohne BOM). Existiert die Datei bereits, vorher nachfragen, ob ergänzt (bestehende Blöcke erhalten, neue anhängen/einsortieren) oder ersetzt werden soll.
5. **Selbstprüfung vor Abgabe:**
   - genau eine Zeile beginnt mit `# ` (keine Kommentar-/Metazeilen mit `#`)
   - jedes Gebiet hat ≥ 3 Räume, jeder Raum ≥ 3 MC-Fragen (Ziel 5–6)
   - jedes Gebiet hat ≥ 10 auto-bewertbare Fragen (Ziel 15+)
   - alle IDs eindeutig, fortlaufend, dreistellig, mit korrektem Präfix
   - kein `unit: null`, keine leeren Pflichtfelder
6. **Import anbieten:** `uv run wissensmark.py import data/markdown/wissensmark_[PRÄFIX].md` — die Vorschau zeigt Warnungen zu Poolgrößen. Danach auf die Review-Ansicht (`/review`) für die Freigabe der draft-Fragen hinweisen.
