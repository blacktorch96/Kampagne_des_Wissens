# Wissensmark – lessons.md

Erkenntnisse aus der Umsetzung, die über den reinen Code hinausgehen: Fallstricke, Entscheidungen, Abweichungen vom Umsetzungsplan und deren Begründung. Pro Eintrag kurz das Arbeitspaket referenzieren.

---

## P0

- `uv init` legt standardmäßig kein `[build-system]` an (App-Modus statt Package-Modus). Für die `src/wissensmark`-Layout aus dem Plan war das nötig, sonst löst `import wissensmark` in Tests und Skripten nicht auf. Ergänzt: `[build-system]` mit `hatchling` plus `[tool.hatch.build.targets.wheel] packages = ["src/wissensmark"]`, dazu `[tool.pytest.ini_options] pythonpath = ["src"]` als zusätzliche Absicherung. Nach `uv sync` installiert sich `wissensmark` editable, `uv run` und `uv run pytest` finden das Package ohne `sys.path`-Hacks.
