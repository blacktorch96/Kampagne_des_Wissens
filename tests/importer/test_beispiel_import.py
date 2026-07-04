"""P1-DoD: docs/konzept/05_beispiel_markdown_import.md wird vollständig und korrekt geparst."""

from pathlib import Path

import pytest

from wissensmark.importer.block_parser import extract_blocks
from wissensmark.importer.md_parser import parse_markdown

EXAMPLE_PATH = (
    Path(__file__).resolve().parents[2] / "docs" / "konzept" / "05_beispiel_markdown_import.md"
)


@pytest.fixture(scope="module")
def parsed_doc():
    """Parst die Beispieldatei einmal pro Testmodul."""
    text = EXAMPLE_PATH.read_text(encoding="utf-8")
    return parse_markdown(text)


def test_frontmatter_fields_match_example(parsed_doc):
    """Alle fünf dokumentierten Frontmatter-Felder werden korrekt gelesen."""
    assert parsed_doc.frontmatter == {
        "title": "Wirtschaftsmathematik",
        "game_region": "Die Logikmark",
        "unlock_mode": "first_three_then_previous_two",
        "default_boss_threshold": "0.8",
        "decay_mode": "simple_7_14_21",
    }


def test_single_region_with_two_areas(parsed_doc):
    """Die Datei enthält eine Region mit genau zwei Gebieten."""
    assert len(parsed_doc.regions) == 1
    region = parsed_doc.regions[0]
    assert region.title == "Wirtschaftsmathematik"
    assert [area.title for area in region.areas] == [
        "Aussagenlogik",
        "Betriebswirtschaftliche Kennzahlen",
    ]


def test_area_game_blocks_parsed_correctly(parsed_doc):
    """Beide Gebiete haben einen game-Block mit Namen und Boss."""
    logik_area, bwl_area = parsed_doc.regions[0].areas
    logik_result = extract_blocks(logik_area.body_lines)
    bwl_result = extract_blocks(bwl_area.body_lines)

    assert logik_result.game_block.fields["name"] == "Ruinen der Aussagenlogik"
    assert logik_result.game_block.fields["boss"] == "Implikationsdrache"
    assert bwl_result.game_block.fields["boss"] == "Renditewyrm"


def test_rooms_per_area_match_example(parsed_doc):
    """Aussagenlogik hat zwei Räume, die Kennzahlen-Gebiet einen Raum."""
    logik_area, bwl_area = parsed_doc.regions[0].areas
    assert [room.title for room in logik_area.rooms] == ["Wahrheitstabellen", "Implikation"]
    assert [room.title for room in bwl_area.rooms] == ["Umsatzrentabilität"]


def test_room_game_blocks_carry_encounter_names(parsed_doc):
    """Jeder Raum hat einen eigenen game-Block mit Encounter-Namen."""
    logik_area = parsed_doc.regions[0].areas[0]
    wahrheits_result = extract_blocks(logik_area.rooms[0].body_lines)
    implikation_result = extract_blocks(logik_area.rooms[1].body_lines)

    assert wahrheits_result.game_block.fields["encounter"] == "Wahrheitswächter"
    assert implikation_result.game_block.fields["encounter"] == "Trugschlusskobold"


def test_total_cards_and_questions_across_document(parsed_doc):
    """Insgesamt drei Karteikarten und drei Fragen sind über alle Räume verteilt."""
    all_cards = []
    all_questions = []
    for area in parsed_doc.regions[0].areas:
        for room in area.rooms:
            result = extract_blocks(room.body_lines)
            all_cards.extend(result.cards)
            all_questions.extend(result.questions)

    assert len(all_cards) == 3
    assert len(all_questions) == 3
    assert {q.id for q in all_questions} == {
        "aussagenlogik-mc-001",
        "aussagenlogik-mc-002",
        "bwl-calc-001",
    }


def test_calculation_question_content_matches_example(parsed_doc):
    """Die Rechenaufgabe bwl-calc-001 hat die im Konzept dokumentierten Werte."""
    bwl_area = parsed_doc.regions[0].areas[1]
    result = extract_blocks(bwl_area.rooms[0].body_lines)
    calc_question = result.questions[0]

    assert calc_question.qtype == "calculation"
    assert calc_question.answer == "25"
    assert calc_question.unit == "%"
    assert calc_question.tolerance == 0.5
