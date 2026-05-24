# AGENTS.md

本仓库包含 **note-to-qa** —— 一个 Python CLI 工具，使用 LLM API 将笔记文档转换为结构化的问答 Markdown 文件。

## 项目结构

```
note-to-qa/
├── pyproject.toml              # 项目配置、入口点
├── src/note_to_qa/
│   ├── cli.py                  # 基于 argparse 的 CLI 入口
│   ├── parser.py               # 文档读取、章节解析、分块
│   ├── llm_client.py           # OpenAI 兼容的 API 客户端
│   ├── qa_generator.py         # 自动生成或回答指定问题
│   ├── formatter.py            # 输出为结构化 Markdown
│   └── types.py                # NoteSection, QAPair, QADocument, Chunk
├── tests/
│   ├── test_parser.py
│   ├── test_formatter.py
│   └── fixtures/               # sample.md, questions.txt
└── examples/                   # input.md, questions.txt
```

## 命令

| 命令 | 说明 |
|---------|------|
| `pip install -e .` | 以开发模式安装包 |
| `python -m pytest tests/` | 运行所有测试 |
| `note-to-qa <input.md>` | 自动生成问答（需要 `LLM_API_KEY`） |
| `note-to-qa <input.md> -q <questions.txt>` | 回答指定问题 |

## CLI 用法

```
note-to-qa <input> [-o output] [-q questions] [--model gpt-4o-mini]
                   [--api-key KEY] [--base-url URL] [--chunk-size 3000]
```

- `LLM_API_KEY` 环境变量（或 `--api-key`）为必填项
- `LLM_BASE_URL` 环境变量支持 OpenAI 兼容的第三方服务
- 默认输出文件：`<input>-qa.md`

## 关键设计说明

- 文档按 Markdown 标题解析为章节，然后分块（约 3000 字符）以适配 LLM 上下文窗口
- 两种模式：**自动**（LLM 从内容中提取问答对）和**指定问题**（用户提供问题，LLM 从内容中回答）
- LLM 响应解析为 JSON 数组；自动模式下按问题文本去重
- 尚无构建/代码检查/格式化工具配置
