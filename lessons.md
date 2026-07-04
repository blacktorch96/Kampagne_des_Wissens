# Wissensmark – lessons.md

Erkenntnisse aus der Umsetzung, die über den reinen Code hinausgehen: Fallstricke, Entscheidungen, Abweichungen vom Umsetzungsplan und deren Begründung. Pro Eintrag kurz das Arbeitspaket referenzieren.

---

## P0

- `uv init` legt standardmäßig kein `[build-system]` an (App-Modus statt Package-Modus). Für die `src/wissensmark`-Layout aus dem Plan war das nötig, sonst löst `import wissensmark` in Tests und Skripten nicht auf. Ergänzt: `[build-system]` mit `hatchling` plus `[tool.hatch.build.targets.wheel] packages = ["src/wissensmark"]`, dazu `[tool.pytest.ini_options] pythonpath = ["src"]` als zusätzliche Absicherung. Nach `uv sync` installiert sich `wissensmark` editable, `uv run` und `uv run pytest` finden das Package ohne `sys.path`-Hacks.

## P1

- Die `game`-/`question`-/`card`-Blockinhalte aus 03_markdown_standard.md sind **kein** gültiges YAML: Options-Texte wie `A: Sie ist falsch, wenn A wahr und B falsch ist.` sind zulässig, aber ein Optionswert mit einem *weiteren* Doppelpunkt (z. B. `A: Regel: X gilt...`) lässt `yaml.safe_load` mit "mapping values are not allowed in this context" abstürzen. Deshalb bewusst kein PyYAML für die Blockinhalte verwendet, sondern ein eigener leniente key:value-Parser (`importer/kv_block.py`), der pro Zeile nur am *ersten* Doppelpunkt trennt. PyYAML bleibt Abhängigkeit für spätere Fälle, wird hier aber nicht gebraucht.
- Fallback-Namen für Gebiete/Räume ohne `game`-Block (siehe 03_markdown_standard.md, Abschnitt "Wenn der Block fehlt") sind in P1 **nicht** implementiert. Die Namensableitung (z. B. "Wächter der {Titel}") braucht die Überschrift *und* Frontmatter-Defaults zusammen und gehört inhaltlich zur Import-Pipeline (P2), nicht zum reinen Strukturparsing. P1 stellt nur sicher, dass Parsing ohne `game`-Block nicht crasht und der Überschriftentitel erhalten bleibt.
- 150-Zeilen-Grenze griff real: `md_parser.py` (Frontmatter + Struktur) und `block_parser.py` (Dataclasses + Scanning + Bau-Funktionen) waren in der ersten Fassung über 150 Zeilen. Aufgeteilt in `frontmatter.py` (Frontmatter-Extraktion) sowie `blocks.py` (Dataclasses) sowie `block_builders.py` (Konstruktion aus geparsten Feldern) — `block_parser.py` selbst enthält jetzt nur noch das Fence-Scanning. Deckt sich mit der Plan-Prognose in Abschnitt 6/10, dass `pipeline.py`/`bosskampf.py` Splitting brauchen; `block_parser.py` gehört offenbar ebenfalls dazu.
