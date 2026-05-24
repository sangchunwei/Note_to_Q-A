from __future__ import annotations

import json
import re
from typing import Optional

from note_to_qa.llm_client import LLMClient
from note_to_qa.parser import chunk_sections, parse_sections, read_document, infer_title
from note_to_qa.types import Chunk, QADocument, QAPair

_AUTO_SYSTEM_PROMPT = """你是专业的知识问答整理助手。
请根据提供的笔记内容，提取出重要的知识点并生成问答对。
要求：
1. 每个问答对必须基于笔记原文，不要编造内容
2. 问题要清晰具体，有实际价值
3. 答案要简洁准确，引用原文关键信息
4. 按原文的章节组织问答对
5. 每个章节提取 2~5 个问答对
6. 如果内容较少，适当减少问答数量
7. 返回格式为 JSON 数组：[{"question": "...", "answer": "..."}]"""

_QUESTIONS_SYSTEM_PROMPT = """你是专业的知识问答整理助手。
请根据提供的笔记内容，回答用户提出的问题。
要求：
1. 每个答案必须基于笔记原文，不要编造
2. 如果笔记中没有相关内容，如实说明"笔记中未涉及此内容"
3. 答案要简洁准确，引用原文关键信息
4. 返回格式为 JSON 数组：[{"question": "...", "answer": "..."}]"""


def _parse_qa_json(text: str) -> list[dict]:
    text = text.strip()
    if text.startswith("```"):
        text = re.sub(r"^```(?:json)?\s*", "", text)
        text = re.sub(r"\s*```$", "", text)
        text = text.strip()
    try:
        data = json.loads(text)
        if isinstance(data, list):
            return data
        return []
    except json.JSONDecodeError:
        return []


def _generate_for_chunk(
    client: LLMClient,
    chunk: Chunk,
    system_prompt: str,
    user_questions: Optional[list[str]] = None,
) -> list[QAPair]:
    if user_questions:
        q_text = "\n".join(f"- {q}" for q in user_questions)
        user_prompt = f"""以下是笔记内容：

{chunk.text}

请回答以下问题（基于上述笔记内容）：

{q_text}"""
    else:
        user_prompt = f"""以下是笔记内容：

{chunk.text}

请从中提取重要的问答对，按章节组织。"""

    raw = client.generate(system_prompt, user_prompt)
    items = _parse_qa_json(raw)

    pairs = []
    for item in items:
        q = (item.get("question") or "").strip()
        a = (item.get("answer") or "").strip()
        if q and a:
            pairs.append(QAPair(question=q, answer=a, section_title=chunk.heading))
    return pairs


def _merge_similar(pairs: list[QAPair]) -> list[QAPair]:
    seen: set[str] = set()
    merged: list[QAPair] = []
    for p in pairs:
        key = p.question.strip().lower()[:50]
        if key not in seen:
            seen.add(key)
            merged.append(p)
    return merged


def generate(
    doc_path: str,
    client: LLMClient,
    questions_path: Optional[str] = None,
    max_chars: int = 3000,
) -> QADocument:
    text = read_document(doc_path)
    title = infer_title(text)
    sections = parse_sections(text)
    chunks = chunk_sections(sections, max_chars)

    user_questions: Optional[list[str]] = None
    if questions_path:
        q_text = read_document(questions_path)
        user_questions = [line.strip() for line in q_text.splitlines() if line.strip()]

    all_pairs: list[QAPair] = []
    system_prompt = _QUESTIONS_SYSTEM_PROMPT if user_questions else _AUTO_SYSTEM_PROMPT

    for chunk in chunks:
        pairs = _generate_for_chunk(client, chunk, system_prompt, user_questions)
        all_pairs.extend(pairs)

    if not user_questions:
        all_pairs = _merge_similar(all_pairs)

    return QADocument(title=title, pairs=all_pairs)
