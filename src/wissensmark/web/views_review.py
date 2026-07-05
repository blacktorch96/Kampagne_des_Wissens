"""Review-Ansicht: Liste aller draft/needs_review-Fragen, Freigabe auf active/needs_review/disabled (P9).

Reiner Komfort über die Kommandozeile bzw. direkte Markdown-Bearbeitung
hinaus - der Status lässt sich weiterhin auch im Markdown ändern und
reimportieren (siehe docs/prompts/fragengenerierung.md).
"""

from __future__ import annotations

import json

from flask import Blueprint, abort, current_app, redirect, render_template, request, url_for

from wissensmark.db.connection import get_connection
from wissensmark.db.repo_questions import get_questions_by_statuses, update_question_status

bp = Blueprint("review", __name__)

_REVIEW_STATUSES = ("draft", "needs_review")
_ALLOWED_TARGET_STATUSES = {"active", "needs_review", "disabled"}


@bp.route("/review")
def review_list():
    """Zeigt alle Fragen im Status draft/needs_review zur fachlichen Prüfung."""
    connection = get_connection(current_app.config["DB_PATH"])
    rows = get_questions_by_statuses(connection, list(_REVIEW_STATUSES))
    connection.close()
    questions = [_build_question_view(row) for row in rows]
    return render_template("review.html", questions=questions)


@bp.route("/review/<int:question_id>/status", methods=["POST"])
def set_status(question_id: int):
    """Setzt den Status einer Frage nach fachlicher Prüfung (active/needs_review/disabled)."""
    new_status = request.form.get("status")
    if new_status not in _ALLOWED_TARGET_STATUSES:
        abort(400)

    connection = get_connection(current_app.config["DB_PATH"])
    now = current_app.config["CLOCK"].now().isoformat()
    update_question_status(connection, question_id, new_status, now)
    connection.commit()
    connection.close()
    return redirect(url_for("review.review_list"))


def _build_question_view(row) -> dict:
    """Baut den Anzeige-Zustand einer Frage für die Review-Liste (Optionen geparst, Kontext lesbar)."""
    return {
        "id": row["id"],
        "qtype": row["qtype"],
        "status": row["status"],
        "question": row["question"],
        "answer": row["answer"],
        "unit": row["unit"],
        "options": json.loads(row["options_json"]) if row["options_json"] else None,
        "area_title": row["area_title"],
        "room_title": row["room_title"],
    }
