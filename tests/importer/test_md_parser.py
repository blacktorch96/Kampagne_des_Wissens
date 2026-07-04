"""Tests für importer/md_parser.py: Frontmatter, Überschriftenhierarchie, Randfälle."""

from wissensmark.importer.md_parser import parse_markdown


def test_frontmatter_is_parsed_into_dict():
    """Frontmatter-Felder landen als key:value im frontmatter-dict."""
    text = "---\ntitle: Wirtschaftsmathematik\ngame_region: Die Logikmark\n---\n\n# Modul\n"
    doc = parse_markdown(text)
    assert doc.frontmatter == {"title": "Wirtschaftsmathematik", "game_region": "Die Logikmark"}


def test_missing_frontmatter_returns_empty_dict():
    """Ohne führendes --- bleibt frontmatter leer, der ganze Text bleibt Body."""
    doc = parse_markdown("# Modul\n\nEinleitungstext.\n")
    assert doc.frontmatter == {}
    assert doc.regions[0].title == "Modul"


def test_missing_closing_delimiter_treats_whole_file_as_body():
    """Ein nicht geschlossenes --- darf nicht den ganzen Body verschlucken."""
    text = "---\ntitle: Ohne Ende\n\n# Modul\n"
    doc = parse_markdown(text)
    assert doc.frontmatter == {}
    assert any(region.title == "Modul" for region in doc.regions)


def test_heading_hierarchy_builds_region_area_room():
    """H1/H2/H3 erzeugen die passende Region/Gebiet/Raum-Schachtelung."""
    text = "# Region\n\n## Gebiet\n\n### Raum\n\nLerntext.\n"
    doc = parse_markdown(text)
    assert len(doc.regions) == 1
    region = doc.regions[0]
    assert region.title == "Region"
    assert len(region.areas) == 1
    area = region.areas[0]
    assert area.title == "Gebiet"
    assert len(area.rooms) == 1
    assert area.rooms[0].title == "Raum"


def test_multiple_regions_and_areas_are_kept_separate():
    """Mehrere H1/H2-Abschnitte erzeugen getrennte Region-/Gebiet-Knoten."""
    text = (
        "# Region A\n\n## Gebiet A1\n\n### Raum A1a\n\n"
        "## Gebiet A2\n\n"
        "# Region B\n\n## Gebiet B1\n"
    )
    doc = parse_markdown(text)
    assert [r.title for r in doc.regions] == ["Region A", "Region B"]
    assert [a.title for a in doc.regions[0].areas] == ["Gebiet A1", "Gebiet A2"]
    assert doc.regions[1].areas[0].title == "Gebiet B1"


def test_crlf_line_endings_parsed_like_lf():
    """CRLF-Dateien werden identisch zu LF-Dateien geparst."""
    lf_text = "# Region\n\n## Gebiet\n\n### Raum\n\nText.\n"
    crlf_text = lf_text.replace("\n", "\r\n")
    doc_lf = parse_markdown(lf_text)
    doc_crlf = parse_markdown(crlf_text)
    assert doc_crlf.regions[0].title == doc_lf.regions[0].title
    assert doc_crlf.regions[0].areas[0].rooms[0].title == "Raum"


def test_umlauts_are_preserved_in_titles():
    """Deutsche Umlaute und ß bleiben in Überschriften unverändert erhalten."""
    text = "# Prüfungsvorbereitung\n\n## Größenordnungen\n\n### Rundäre Wärmelehre\n"
    doc = parse_markdown(text)
    assert doc.regions[0].title == "Prüfungsvorbereitung"
    assert doc.regions[0].areas[0].title == "Größenordnungen"
    assert doc.regions[0].areas[0].rooms[0].title == "Rundäre Wärmelehre"


def test_heading_like_line_inside_fence_is_not_treated_as_heading():
    """Ein '#' innerhalb eines Codezauns darf keine neue Region erzeugen."""
    text = (
        "# Region\n\n## Gebiet\n\n### Raum\n\n"
        "```text\n# Das ist kein Header\n```\n\n"
        "Lerntext danach.\n"
    )
    doc = parse_markdown(text)
    assert len(doc.regions) == 1
    assert len(doc.regions[0].areas) == 1
    assert len(doc.regions[0].areas[0].rooms) == 1


def test_missing_game_block_still_parses_heading_title():
    """Fehlt der game-Block, bleibt die Überschrift trotzdem als Grundlage für Fallback-Namen erhalten."""
    text = "# Region\n\n## Aussagenlogik\n\nEinleitungstext ohne game-Block.\n"
    doc = parse_markdown(text)
    assert doc.regions[0].areas[0].title == "Aussagenlogik"
