#!/usr/bin/env python3
"""Hardened RALPH Stop hook with stop_hook_active guard, session isolation, and circuit-breaker check.

Fixes known production bugs:
- anthropics/claude-plugins-official#5312 (honors stop_hook_active: true)
- anthropics/claude-code#38686 (enforces non-empty session_id match)
- Fails OPEN on internal parse errors so live sessions are never bricked.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path


def parse_state(path: Path) -> dict[str, str]:
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        return {}
    end = text.find("\n---", 4)
    if end == -1:
        return {}
    out: dict[str, str] = {}
    for line in text[4:end].splitlines():
        if ":" in line and not line.startswith("#"):
            k, v = line.split(":", 1)
            out[k.strip()] = v.strip().strip('"').strip("'")
    return out


def main() -> int:
    raw = sys.stdin.read().strip()
    if not raw:
        return 0
    try:
        payload = json.loads(raw)
    except json.JSONDecodeError:
        return 0

    # CRITICAL FIX #5312: never re-block if already inside a stop-hook continuation
    if payload.get("stop_hook_active") is True:
        return 0

    state_file = Path(".claude/ralph-loop.local.md")
    if not state_file.is_file():
        return 0

    state = parse_state(state_file)
    if state.get("active", "false").lower() != "true":
        return 0

    # CRITICAL FIX #38686: require matching non-empty session_id
    state_sid = state.get("session_id", "").strip()
    event_sid = str(payload.get("session_id", "")).strip()
    if not state_sid or (event_sid and state_sid != event_sid):
        return 0

    try:
        iteration = int(state.get("iteration", "0"))
        max_iter = int(state.get("max_iterations", "10"))
    except ValueError:
        return 0

    if max_iter <= 0 or iteration >= max_iter:
        return 0

    last_msg = str(payload.get("last_assistant_message", ""))
    promise = state.get("completion_promise", "<promise>COMPLETE</promise>")
    if promise and promise in last_msg and "EXIT_SIGNAL: true" in last_msg:
        return 0

    sys.stderr.write(
        f"[RALPH Stop Hook] Iteration {iteration + 1}/{max_iter}: continue with next passing=false story "
        f"or emit both 'EXIT_SIGNAL: true' and '{promise}' when all checks pass.\n"
    )
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
