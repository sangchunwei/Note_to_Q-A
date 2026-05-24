from __future__ import annotations

from collections import defaultdict

from note_to_qa.types import QADocument


def format_doc(doc: QADocument) -> str:
    lines: list[str] = []
    lines.append(f"# Q&A - {doc.title}")
    lines.append("")

    by_section: dict[str, list[tuple[int, str, str]]] = defaultdict(list)
    for i, p in enumerate(doc.pairs):
        by_section[p.section_title].append((i, p.question, p.answer))

    for section, items in by_section.items():
        lines.append(f"## {section}")
        lines.append("")
        for _, q, a in items:
            lines.append(f"### Q: {q}")
            lines.append("")
            lines.append(a)
            lines.append("")

    return "\n".join(lines)
