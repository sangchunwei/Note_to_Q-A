from __future__ import annotations

import argparse
import sys

from note_to_qa.formatter import format_doc
from note_to_qa.llm_client import LLMClient
from note_to_qa.qa_generator import generate


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="note-to-qa",
        description="将笔记文档转换为结构化 Q&A 文档",
    )
    p.add_argument("input", help="笔记文件路径 (.md / .txt)")
    p.add_argument("-o", "--output", help="输出路径（默认: <input>-qa.md）")
    p.add_argument("-q", "--questions", help="问题列表文件（每行一个问题）")
    p.add_argument("--model", default="gpt-4o-mini", help="LLM 模型名")
    p.add_argument("--api-key", help="OpenAI API key（默认: 环境变量 LLM_API_KEY）")
    p.add_argument("--base-url", help="API 基础地址（兼容 OpenAI 接口的第三方服务）")
    p.add_argument("--chunk-size", type=int, default=3000, help="每块最大字符数")
    p.add_argument("--quiet", action="store_true", help="静默模式，不输出进度信息")
    return p


def main(argv: list[str] | None = None) -> None:
    parser = build_parser()
    args = parser.parse_args(argv)

    if not args.quiet:
        print(f"📖 Reading: {args.input}", file=sys.stderr)

    client = LLMClient(
        api_key=args.api_key,
        base_url=args.base_url,
        model=args.model,
    )

    if not client.api_key:
        print("Error: LLM_API_KEY not set. Provide --api-key or set LLM_API_KEY env var.", file=sys.stderr)
        sys.exit(1)

    try:
        if not args.quiet:
            print(f"🤖 Generating Q&A (model: {client.model})...", file=sys.stderr)
        doc = generate(
            doc_path=args.input,
            client=client,
            questions_path=args.questions,
            max_chars=args.chunk_size,
        )
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)

    output = format_doc(doc)
    out_path = args.output or _default_output(args.input)

    with open(out_path, "w", encoding="utf-8") as f:
        f.write(output)

    if not args.quiet:
        print(f"✅ Done -> {out_path} ({len(doc.pairs)} Q&A pairs)", file=sys.stderr)


def _default_output(input_path: str) -> str:
    if input_path.endswith(".md"):
        return input_path.replace(".md", "-qa.md")
    return input_path + "-qa.md"


if __name__ == "__main__":
    main()
