from __future__ import annotations

from dataclasses import dataclass, field
from typing import Optional


@dataclass
class NoteSection:
    title: str
    content: str
    level: int = 1


@dataclass
class QAPair:
    question: str
    answer: str
    section_title: str = ""


@dataclass
class QADocument:
    title: str
    pairs: list[QAPair] = field(default_factory=list)


@dataclass
class Chunk:
    index: int
    heading: str
    text: str
