"""Flask-App-Factory: erstellt und konfiguriert die Wissensmark-Webanwendung."""

from __future__ import annotations

from pathlib import Path

from flask import Flask

from wissensmark.clock import Clock, SystemClock
from wissensmark.config import DB_PATH as DEFAULT_DB_PATH


def create_app(clock: Clock | None = None, db_path: Path | None = None) -> Flask:
    """Erstellt die Flask-App, registriert Blueprints und konfiguriert Clock/DB-Pfad.

    clock/db_path sind injizierbar, damit Tests eine FixedClock und eine
    temporäre Test-Datenbank verwenden können, ohne die globale Konfiguration
    zu verändern.
    """
    app = Flask(__name__)
    app.config["CLOCK"] = clock or SystemClock()
    app.config["DB_PATH"] = db_path or DEFAULT_DB_PATH

    from wissensmark.web.views_area import bp as area_bp
    from wissensmark.web.views_map import bp as map_bp

    app.register_blueprint(map_bp)
    app.register_blueprint(area_bp)

    return app
