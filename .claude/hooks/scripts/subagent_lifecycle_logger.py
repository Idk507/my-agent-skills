#!/usr/bin/env python3
"""SubagentStart / SubagentStop telemetry logger.

Source: https://github.com/shanraisshan/claude-code-best-practice
"""
from __future__ import annotations

import json
import sys
from datetime import datetime, timezone
from pathlib import Path


def main() -> int:
    raw = sys.stdin.read().strip()
    payload = {}
    if raw:
        try:
            payload = json.loads(raw)
        except json.JSONDecodeError:
            payload = {"raw": raw[:500]}

    log_dir = Path(".claude/hooks/logs")
    log_dir.mkdir(parents=True, exist_ok=True)
    record = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "event": payload.get("hook_event_name", "SubagentLifecycle"),
        "agent_type": payload.get("agent_type", payload.get("subagent_type", "unknown")),
        "session_id": payload.get("session_id", ""),
    }
    with (log_dir / "hooks-log.jsonl").open("a", encoding="utf-8") as fh:
        fh.write(json.dumps(record) + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
