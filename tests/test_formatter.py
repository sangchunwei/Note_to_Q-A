from note_to_qa.formatter import format_doc
from note_to_qa.types import QADocument, QAPair


def test_format_doc_basic():
    doc = QADocument(
        title="Python Notes",
        pairs=[
            QAPair(question="What is X?", answer="X is ...", section_title="Intro"),
            QAPair(question="How Y works?", answer="Y works by ...", section_title="Details"),
        ],
    )
    result = format_doc(doc)
    assert "# Q&A - Python Notes" in result
    assert "## Intro" in result
    assert "### Q: What is X?" in result
    assert "X is ..." in result
    assert "## Details" in result
    assert "### Q: How Y works?" in result
    assert "Y works by ..." in result


def test_format_doc_empty():
    doc = QADocument(title="Empty", pairs=[])
    result = format_doc(doc)
    assert "# Q&A - Empty" in result
    assert result.strip() == "# Q&A - Empty"
