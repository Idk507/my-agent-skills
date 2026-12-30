#!/usr/bin/env python3
"""Stop hook enforcing session turn/budget ceiling (modeled on phuryn/burnstop).

Honors stop_hook_active: true and fails OPEN on internal errors.
"""
from __future__ import annotations

import json
import os
import sys
from pathlib import Path

STATE_FILE = Path(".claude/hooks/logs/burnstop-state.json")
MAX_TURNS = int(os.getenv("BURNSTOP_MAX_TURNS", "0"))  # 0 = advisory/unlimited unless armed


def main() -> int:
    if os.getenv("EMERGENCY_DISABLE_BURNSTOP") == "1":
        return 0
    try:
        raw = sys.stdin.read().strip()
        payload = json.loads(raw) if raw else {}
        if payload.get("stop_hook_active") is True:
            return 0
        STATE_FILE.parent.mkdir(parents=True, exist_ok=True)
        turns = 0
        if STATE_FILE.is_file():
            turns = int(json.loads(STATE_FILE.read_text(encoding="utf-8")).get("turns", 0))
        turns += 1
        STATE_FILE.write_text(json.dumps({"turns": turns}), encoding="utf-8")
        if MAX_TURNS > 0 and turns >= MAX_TURNS:
            sys.stderr.write(f"[Burnstop] Session turn cap reached ({turns}/{MAX_TURNS}). Summarize status and await operator reset.\n")
            return 2
        return 0
    except Exception:
        return 0


if __name__ == "__main__":
    raise SystemExit(main())
