from __future__ import annotations

import os
import re
from typing import Optional

from note_to_qa.types import Chunk, NoteSection


def read_document(path: str) -> str:
    path = os.path.expanduser(path)
    if not os.path.isfile(path):
        raise FileNotFoundError(f"File not found: {path}")
    with open(path, encoding="utf-8") as f:
        return f.read()


def infer_title(text: str) -> str:
    for line in text.splitlines():
        stripped = line.strip()
        if stripped.startswith("# "):
            return stripped[2:].strip()
        if stripped.startswith("title:"):
            return stripped.split(":", 1)[1].strip()
    name = "Untitled"
    return name


def parse_sections(text: str) -> list[NoteSection]:
    lines = text.splitlines()
    sections: list[NoteSection] = []
    current_title = "General"
    current_level = 1
    current_content: list[str] = []

    def flush():
        body = "\n".join(current_content).strip()
        if body:
            sections.append(NoteSection(current_title, body, current_level))

    heading_pattern = re.compile(r"^(#{1,6})\s+(.+)$")

    for line in lines:
        m = heading_pattern.match(line)
        if m:
            flush()
            current_level = len(m.group(1))
            current_title = m.group(2).strip()
            current_content = []
        else:
            current_content.append(line)

    flush()
    return sections if sections else [NoteSection("General", text.strip(), 1)]


_CHUNK_TARGET_SIZE = 3000


def chunk_sections(sections: list[NoteSection], max_chars: int = _CHUNK_TARGET_SIZE) -> list[Chunk]:
    chunks: list[Chunk] = []
    buffer: list[str] = []
    buffer_heading = ""
    buffer_len = 0

    for sec in sections:
        block = f"## {sec.title}\n{sec.content}"
        block_len = len(block)

        if buffer_len + block_len > max_chars and buffer:
            chunks.append(Chunk(len(chunks), buffer_heading, "\n\n".join(buffer)))
            buffer = []
            buffer_heading = sec.title
            buffer_len = 0

        if not buffer:
            buffer_heading = sec.title
        buffer.append(block)
        buffer_len += block_len

    if buffer:
        chunks.append(Chunk(len(chunks), buffer_heading, "\n\n".join(buffer)))

    return chunks
