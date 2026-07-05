"""Flask-App-Factory: erstellt und konfiguriert die Wissensmark-Webanwendung."""

from __future__ import annotations

import os
from pathlib import Path

import click
from flask import Flask

from wissensmark.clock import Clock, SystemClock
from wissensmark.config import DB_PATH as DEFAULT_DB_PATH
from wissensmark.db.bootstrap import ensure_database

_DEV_SECRET_KEY = "dev-only-single-user-local-tool"


def create_app(clock: Clock | None = None, db_path: Path | None = None) -> Flask:
    """Erstellt die Flask-App, registriert Blueprints/CLI-Kommandos und konfiguriert Clock/DB-Pfad.

    clock/db_path sind injizierbar, damit Tests eine FixedClock und eine
    temporäre Test-Datenbank verwenden können. Die Datenbank wird bei Bedarf
    automatisch mit aktuellem Schema angelegt (ensure_database ist idempotent).
    """
    app = Flask(__name__)
    resolved_db_path = db_path or DEFAULT_DB_PATH
    ensure_database(resolved_db_path)

    app.config["CLOCK"] = clock or SystemClock()
    app.config["DB_PATH"] = resolved_db_path
    app.secret_key = os.environ.get("WISSENSMARK_SECRET_KEY", _DEV_SECRET_KEY)

    from wissensmark.web.views_area import bp as area_bp
    from wissensmark.web.views_map import bp as map_bp
    from wissensmark.web.views_review import bp as review_bp
    from wissensmark.web.views_unit import bp as unit_bp

    app.register_blueprint(map_bp)
    app.register_blueprint(area_bp)
    app.register_blueprint(unit_bp)
    app.register_blueprint(review_bp)
    _register_cli(app)

    return app


def _register_cli(app: Flask) -> None:
    """Registriert `flask import <datei>` als CLI-Kommando."""

    @app.cli.command("import")
    @click.argument("path", type=click.Path(exists=True, path_type=Path))
    def import_command(path: Path) -> None:
        """Importiert eine Markdown-Datei (Vorschau, Bestätigung, Übernahme)."""
        from wissensmark.importer.cli import run_import

        run_import(path, app.config["DB_PATH"])
