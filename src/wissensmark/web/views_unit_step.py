"""Zeigt den aktuellen Schritt (Frage oder Karte) einer laufenden Lerneinheit und wertet Antworten aus."""

from __future__ import annotations

import json

from flask import current_app, redirect, render_template, request, url_for

from wissensmark.db.connection import get_connection
from wissensmark.db.repo_areas import get_area_by_id
from wissensmark.db.repo_cards import get_card_by_id
from wissensmark.db.repo_progress import record_answer
from wissensmark.db.repo_questions import get_question_by_id
from wissensmark.game.grading import grade_calculation_answer, grade_multiple_choice_answer
from wissensmark.web.unit_blueprint import bp
from wissensmark.web.unit_session import advance, get_active_run, reveal_card

_CARD_UNIT_TYPES = {"kartenrast"}
_SELF_RATING_SCORES = {"gewusst": 1.0, "unsicher": 0.5, "nicht_gewusst": 0.0}


@bp.route("/einheit/schritt")
def step():
    """Zeigt die aktuelle Frage oder Karte des laufenden Durchlaufs."""
    run = get_active_run()
    if run is None:
        return redirect(url_for("map.world_map"))

    feedback = request.args.get("feedback")
    correct_answer = request.args.get("correct_answer")

    if run["current_index"] >= len(run["item_ids"]):
        if feedback is None:
            return redirect(url_for("unit.finish"))
        # Feedback zur letzten Frage/Karte erst zeigen, bevor es zum Ergebnis geht -
        # sonst ginge gerade die Rückmeldung zur letzten (oft entscheidenden) Antwort verloren.
        return render_template("unit_step_done.html", feedback=feedback, correct_answer=correct_answer)

    connection = get_connection(current_app.config["DB_PATH"])
    item_id = run["item_ids"][run["current_index"]]
    index, total = run["current_index"] + 1, len(run["item_ids"])

    if run["unit_type"] in _CARD_UNIT_TYPES:
        card = get_card_by_id(connection, item_id)
        connection.close()
        return render_template("unit_card.html", card=card, index=index, total=total, revealed=run.get("revealed", False))

    question = get_question_by_id(connection, item_id)
    boss_name = None
    if run["unit_type"] == "bosskampf":
        area = get_area_by_id(connection, run["area_id"])
        boss_name = area["boss_name"] if area else None
    connection.close()
    options = json.loads(question["options_json"]) if question["options_json"] else None
    return render_template(
        "unit_question.html",
        question=question,
        options=options,
        index=index,
        total=total,
        feedback=feedback,
        correct_answer=correct_answer,
        boss_name=boss_name,
    )


@bp.route("/einheit/schritt/aufdecken")
def reveal():
    """Deckt bei einer Kartenrast die Rückseite der aktuellen Karte auf."""
    reveal_card()
    return redirect(url_for("unit.step"))


@bp.route("/einheit/antwort", methods=["POST"])
def answer():
    """Nimmt die Antwort/Bewertung zum aktuellen Schritt entgegen, speichert sie und rückt vor."""
    run = get_active_run()
    if run is None:
        return redirect(url_for("map.world_map"))

    connection = get_connection(current_app.config["DB_PATH"])
    now = current_app.config["CLOCK"].now().isoformat()
    item_id = run["item_ids"][run["current_index"]]

    if run["unit_type"] in _CARD_UNIT_TYPES:
        self_rating = request.form["self_rating"]
        record_answer(
            connection, session_id=run["session_id"], question_id=None, card_id=item_id,
            given_answer=None, is_correct=None, self_rating=self_rating, now=now,
        )
        connection.commit()
        connection.close()
        advance(score_delta=_SELF_RATING_SCORES[self_rating])
        return redirect(url_for("unit.step"))

    question = get_question_by_id(connection, item_id)
    given = request.form["antwort"]
    if question["qtype"] == "multiple_choice":
        correct = grade_multiple_choice_answer(given, question["answer"])
    else:
        correct = grade_calculation_answer(given, question["answer"], question["unit"], question["tolerance"])

    correct_answer = None if correct else _format_correct_answer(question)

    record_answer(
        connection, session_id=run["session_id"], question_id=item_id, card_id=None,
        given_answer=given, is_correct=correct, self_rating=None, now=now,
    )
    connection.commit()
    connection.close()
    advance(correct=correct)
    return redirect(
        url_for("unit.step", feedback="richtig" if correct else "falsch", correct_answer=correct_answer)
    )


def _format_correct_answer(question) -> str:
    """Formatiert die korrekte Antwort für die Feedback-Anzeige nach falscher Antwort."""
    if question["qtype"] == "multiple_choice":
        options = json.loads(question["options_json"]) if question["options_json"] else {}
        letter = question["answer"]
        text = options.get(letter)
        return f"{letter} – {text}" if text else letter
    unit = f" {question['unit']}" if question["unit"] else ""
    return f"{question['answer']}{unit}"
