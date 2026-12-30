#!/usr/bin/env python3
"""PostToolUse hook: logs file edits and reports quick syntax/lint checks.

Sources:
- https://github.com/shanraisshan/claude-code-best-practice (PostToolUse auto-format & JSONL logging)
"""
from __future__ import annotations

import json
import py_compile
import sys
from datetime import datetime, timezone
from pathlib import Path


def log_event(entry: dict) -> None:
    log_dir = Path(".claude/hooks/logs")
    log_dir.mkdir(parents=True, exist_ok=True)
    log_file = log_dir / "hooks-log.jsonl"
    entry["timestamp"] = datetime.now(timezone.utc).isoformat()
    with log_file.open("a", encoding="utf-8") as fh:
        fh.write(json.dumps(entry) + "\n")


def main() -> int:
    raw = sys.stdin.read().strip()
    if not raw:
        return 0
    try:
        payload = json.loads(raw)
    except json.JSONDecodeError:
        return 0

    tool_name = str(payload.get("tool_name", ""))
    tool_input = payload.get("tool_input") or {}
    file_path = tool_input.get("file_path") or tool_input.get("path") or ""

    status = "ok"
    detail = ""
    if file_path and str(file_path).endswith(".py") and Path(file_path).is_file():
        try:
            py_compile.compile(str(file_path), doraise=True)
        except py_compile.PyCompileError as exc:
            status = "syntax_error"
            detail = str(exc)
            sys.stderr.write(f"[PostToolUse] Python syntax error in {file_path}: {exc}\n")

    if file_path and str(file_path).endswith(".json") and Path(file_path).is_file():
        try:
            json.loads(Path(file_path).read_text(encoding="utf-8"))
        except Exception as exc:
            status = "json_error"
            detail = str(exc)
            sys.stderr.write(f"[PostToolUse] JSON syntax error in {file_path}: {exc}\n")

    log_event({"event": "PostToolUse", "tool": tool_name, "file": file_path, "status": status, "detail": detail})
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
