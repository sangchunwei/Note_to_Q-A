from pathlib import Path

from note_to_qa.parser import chunk_sections, infer_title, parse_sections, read_document

FIXTURES = Path(__file__).parent / "fixtures"


def test_read_document():
    text = read_document(str(FIXTURES / "sample.md"))
    assert text.startswith("# Python 基础笔记")
    assert "列表推导式" in text


def test_infer_title():
    text = "# Hello World\nsome content"
    assert infer_title(text) == "Hello World"

    text = "title: My Doc\ncontent"
    assert infer_title(text) == "My Doc"

    text = "no title here"
    assert infer_title(text) == "Untitled"


def test_parse_sections():
    text = """# Title

## Sec 1
content one

## Sec 2
content two"""
    sections = parse_sections(text)
    assert len(sections) == 2
    assert sections[0].title == "Sec 1"
    assert sections[1].title == "Sec 2"


def test_chunk_sections():
    text = read_document(str(FIXTURES / "sample.md"))
    sections = parse_sections(text)
    chunks = chunk_sections(sections, max_chars=500)
    assert len(chunks) >= 1
    assert all(c.text for c in chunks)
