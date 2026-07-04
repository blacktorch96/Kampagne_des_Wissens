"""Tests für importer/block_parser.py: game-/question-/card-Blöcke, Randfälle."""

from wissensmark.importer.block_parser import extract_blocks


def test_game_block_area_is_parsed():
    """Ein game-Block mit type: area liefert block_type und Felder korrekt."""
    lines = [
        "```game",
        "type: area",
        "name: Ruinen der Aussagenlogik",
        "boss: Implikationsdrache",
        "recommended_level: 1",
        "boss_threshold: 0.8",
        "```",
        "Lerntext.",
    ]
    result = extract_blocks(lines)
    assert result.game_block is not None
    assert result.game_block.block_type == "area"
    assert result.game_block.fields["name"] == "Ruinen der Aussagenlogik"
    assert result.game_block.fields["boss"] == "Implikationsdrache"
    assert "Lerntext." in result.lerntext_lines


def test_game_block_room_is_parsed():
    """Ein game-Block mit type: room liefert encounter und preferred_unit."""
    lines = [
        "```game",
        "type: room",
        "name: Kammer der Wahrheitstabellen",
        "encounter: Wahrheitswächter",
        "preferred_unit: encounter",
        "```",
    ]
    result = extract_blocks(lines)
    assert result.game_block.block_type == "room"
    assert result.game_block.fields["encounter"] == "Wahrheitswächter"


def test_missing_game_block_returns_none():
    """Ohne game-Fence bleibt game_block None, es wird nicht geraten oder gecrasht."""
    result = extract_blocks(["Nur Lerntext, kein Block."])
    assert result.game_block is None


def test_multiple_choice_question_with_options_is_parsed():
    """Eine question mit options-Mapping wird korrekt in ein dict zerlegt."""
    lines = [
        "```question",
        "type: multiple_choice",
        "id: aussagenlogik-mc-001",
        "status: active",
        "difficulty: 1",
        "question: Welche Aussage ist korrekt?",
        "options:",
        "  A: Sie ist nur wahr, wenn A und B wahr sind.",
        "  B: Sie ist falsch, wenn A wahr und B falsch ist.",
        "answer: B",
        "```",
    ]
    result = extract_blocks(lines)
    assert len(result.questions) == 1
    question = result.questions[0]
    assert question.qtype == "multiple_choice"
    assert question.id == "aussagenlogik-mc-001"
    assert question.difficulty == 1
    assert question.options == {
        "A": "Sie ist nur wahr, wenn A und B wahr sind.",
        "B": "Sie ist falsch, wenn A wahr und B falsch ist.",
    }
    assert question.answer == "B"


def test_option_value_with_colon_is_preserved_in_full():
    """Ein Doppelpunkt im Optionstext darf den Wert nicht abschneiden (kein YAML-Fehler)."""
    lines = [
        "```question",
        "type: multiple_choice",
        "question: Was gilt?",
        "options:",
        "  A: Regel: X gilt immer, wenn Y gilt.",
        "  B: Andere Antwort.",
        "answer: A",
        "```",
    ]
    result = extract_blocks(lines)
    assert result.questions[0].options["A"] == "Regel: X gilt immer, wenn Y gilt."


def test_calculation_question_parses_tolerance_and_unit():
    """Eine Rechenaufgabe liefert answer, unit und tolerance als korrekt typisierte Werte."""
    lines = [
        "```question",
        "type: calculation",
        "id: bwl-calc-001",
        "question: Wie hoch ist die Umsatzrentabilität?",
        "answer: 25",
        "unit: %",
        "tolerance: 0.5",
        "```",
    ]
    result = extract_blocks(lines)
    question = result.questions[0]
    assert question.answer == "25"
    assert question.unit == "%"
    assert question.tolerance == 0.5


def test_calculation_question_accepts_german_comma_tolerance():
    """Die Toleranz akzeptiert auch deutsches Komma als Dezimaltrennzeichen."""
    lines = ["```question", "type: calculation", "answer: 25", "tolerance: 0,5", "```"]
    result = extract_blocks(lines)
    assert result.questions[0].tolerance == 0.5


def test_question_missing_required_fields_does_not_crash():
    """Fehlende Pflichtfelder (hier: answer, options) führen zu None statt Absturz."""
    lines = ["```question", "type: multiple_choice", "question: Frage ohne Antwort?", "```"]
    result = extract_blocks(lines)
    question = result.questions[0]
    assert question.answer is None
    assert question.options is None


def test_card_block_is_parsed():
    """Ein card-Block liefert front und back korrekt."""
    lines = [
        "```card",
        "id: aussagenlogik-card-001",
        "status: active",
        "front: Was ist eine Aussage?",
        "back: Ein Satz mit eindeutigem Wahrheitswert.",
        "```",
    ]
    result = extract_blocks(lines)
    assert len(result.cards) == 1
    card = result.cards[0]
    assert card.front == "Was ist eine Aussage?"
    assert card.back == "Ein Satz mit eindeutigem Wahrheitswert."


def test_card_missing_back_does_not_crash():
    """Eine card ohne back-Feld liefert back=None statt eines Fehlers."""
    lines = ["```card", "id: x", "front: Nur Vorderseite.", "```"]
    result = extract_blocks(lines)
    assert result.cards[0].back is None


def test_opaque_fenced_block_does_not_break_following_card():
    """Ein fremder Codezaun (```text) im Lerntext stört nachfolgende card-Erkennung nicht."""
    lines = [
        "Einleitung.",
        "```text",
        "Beispieltext mit ``` ähnlichem Inhalt drin? Nein, echte Backticks:",
        "kein Fence, nur Text.",
        "```",
        "```card",
        "id: x",
        "front: Frage?",
        "back: Antwort.",
        "```",
    ]
    result = extract_blocks(lines)
    assert len(result.cards) == 1
    assert result.cards[0].front == "Frage?"
    assert "```text" in result.lerntext_lines


def test_multiple_questions_and_cards_are_all_collected():
    """Mehrere question- und card-Blöcke im selben Abschnitt werden alle erfasst."""
    lines = [
        "```card",
        "id: c1",
        "front: F1",
        "back: B1",
        "```",
        "```card",
        "id: c2",
        "front: F2",
        "back: B2",
        "```",
        "```question",
        "type: multiple_choice",
        "id: q1",
        "answer: A",
        "```",
        "```question",
        "type: calculation",
        "id: q2",
        "answer: 5",
        "```",
    ]
    result = extract_blocks(lines)
    assert [c.id for c in result.cards] == ["c1", "c2"]
    assert [q.id for q in result.questions] == ["q1", "q2"]
