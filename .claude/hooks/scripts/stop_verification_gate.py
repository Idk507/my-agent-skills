#!/usr/bin/env python3
"""Stop hook: logs turn completion and reminds agent of verification gate if dirty secrets exist.

Sources:
- https://github.com/shanraisshan/claude-code-best-practice (Stop hook verification nudge)
- https://github.com/addyosmani/agent-skills (verification gates)
"""
from __future__ import annotations

import json
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path


def log_event(entry: dict) -> None:
    log_dir = Path(".claude/hooks/logs")
    log_dir.mkdir(parents=True, exist_ok=True)
    entry["timestamp"] = datetime.now(timezone.utc).isoformat()
    with (log_dir / "hooks-log.jsonl").open("a", encoding="utf-8") as fh:
        fh.write(json.dumps(entry) + "\n")


def check_git_untracked_env() -> list[str]:
    try:
        res = subprocess.run(
            ["git", "status", "--porcelain"],
            capture_output=True,
            text=True,
            timeout=5,
            check=False,
        )
        if res.returncode != 0:
            return []
        flagged = []
        for line in res.stdout.splitlines():
            path = line[3:].strip()
            if path.endswith((".env", ".pem", ".key")) and not path.endswith(".example"):
                flagged.append(path)
        return flagged
    except Exception:
        return []


def main() -> int:
    raw = sys.stdin.read().strip()
    if raw:
        try:
            if json.loads(raw).get("stop_hook_active") is True:
                return 0
        except Exception:
            pass
    flagged = check_git_untracked_env()
    log_event({"event": "Stop", "flagged_sensitive_files": flagged})
    if flagged:
        sys.stderr.write(
            "[Stop Gate] Sensitive-looking files detected in git status: "
            + ", ".join(flagged)
            + ". Ensure they are git-ignored before finishing.\n"
        )
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
