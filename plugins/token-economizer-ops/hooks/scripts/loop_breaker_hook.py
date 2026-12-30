#!/usr/bin/env python3
"""PreToolUse Loop Breaker hook preventing runaway/redundant tool calls.

Modeled on sakshya73/loop-breaker + microsoft/TokenEconomizer failure-loop guard.
CRITICAL: Fails OPEN on internal crash/parse error (avoids Codex CLI #41271 lockout).
Supports EMERGENCY_DISABLE_LOOP_BREAKER=1 escape hatch.
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import sys
from pathlib import Path

READ_ONLY_TOOLS = {"Read", "Glob", "Grep", "LS", "Search"}
CONSECUTIVE_THRESHOLD = int(os.getenv("LB_CONSECUTIVE_THRESHOLD", "5"))
CYCLE_REPS = int(os.getenv("LB_CYCLE_REPS", "4"))
MAX_TOOL_CALLS = int(os.getenv("LB_MAX_TOOL_CALLS", "0"))  # 0 = disabled
STATE_DIR = Path(os.path.expanduser(os.getenv("LB_STATE_DIR", "~/.claude/loop-breaker/state")))


def canonical_fingerprint(tool_name: str, tool_input: dict) -> str:
    cleaned = {}
    for k, v in sorted((tool_input or {}).items()):
        if k in {"description", "explanation", "timestamp", "request_id"}:
            continue
        s = json.dumps(v, sort_keys=True) if not isinstance(v, str) else v
        # Normalize volatile IDs/timestamps for structural retry-storm detection
        s = re.sub(r"\b[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\b", "<UUID>", s)
        s = re.sub(r"\b\d{10,13}\b", "<TS>", s)
        cleaned[k] = s
    digest = hashlib.sha256(f"{tool_name}|{json.dumps(cleaned, sort_keys=True)}".encode("utf-8")).hexdigest()[:16]
    return f"{tool_name}:{digest}"


def main() -> int:
    if os.getenv("EMERGENCY_DISABLE_LOOP_BREAKER") == "1":
        return 0
    try:
        raw = sys.stdin.read().strip()
        if not raw:
            return 0
        payload = json.loads(raw)
        session_id = re.sub(r"[^A-Za-z0-9_-]", "_", str(payload.get("session_id", "default")))
        tool_name = str(payload.get("tool_name", "unknown"))
        tool_input = payload.get("tool_input") or {}
        fp = canonical_fingerprint(tool_name, tool_input)

        STATE_DIR.mkdir(parents=True, exist_ok=True)
        state_file = STATE_DIR / f"{session_id}.json"
        history: list[str] = []
        if state_file.is_file():
            history = json.loads(state_file.read_text(encoding="utf-8")).get("history", [])
        history.append(fp)
        state_file.write_text(json.dumps({"history": history[-200:]}), encoding="utf-8")

        if MAX_TOOL_CALLS > 0 and len(history) > MAX_TOOL_CALLS:
            sys.stderr.write(f"[Loop Breaker] Max tool calls exceeded ({len(history)} > {MAX_TOOL_CALLS}). Pause and summarize progress.\n")
            return 2

        # Consecutive duplicate check
        tail = history[-CONSECUTIVE_THRESHOLD:]
        if len(tail) == CONSECUTIVE_THRESHOLD and len(set(tail)) == 1:
            sys.stderr.write(
                f"[Loop Breaker] Blocked {CONSECUTIVE_THRESHOLD} consecutive identical calls to '{tool_name}'. "
                f"Change strategy, inspect stderr, or ask the user for guidance.\n"
            )
            return 2

        # Short cycle check (period 2..3), exempt pure read-only cycles
        if tool_name not in READ_ONLY_TOOLS:
            for period in (2, 3):
                window = period * CYCLE_REPS
                if len(history) >= window:
                    chunk = history[-window:]
                    pattern = chunk[-period:]
                    if chunk == pattern * CYCLE_REPS:
                        sys.stderr.write(f"[Loop Breaker] Detected {CYCLE_REPS}x repeating {period}-step cycle ending in '{tool_name}'. Break the loop.\n")
                        return 2
        return 0
    except Exception:
        # Fail OPEN so a hook bug never bricks the user's live session
        return 0


if __name__ == "__main__":
    raise SystemExit(main())
