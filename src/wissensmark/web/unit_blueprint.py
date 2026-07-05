"""Gemeinsames Blueprint-Objekt für die Einheiten-UI, verteilt auf mehrere Dateien.

Die Aufteilung (start/step/result) hält jede Datei unter der 150-Zeilen-
Konvention; alle Routen landen dennoch auf demselben Blueprint "unit".
"""

from flask import Blueprint

bp = Blueprint("unit", __name__)
