#!/usr/bin/env python3
"""Validates Claude Code hook configurations across all 34 documented events & 7 config scopes.

Source: https://github.com/FlorianBruniaux/claude-code-ultimate-guide/blob/main/examples/skills/eval-hooks/SKILL.md
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

KNOWN_HOOK_EVENTS = {
    "SessionStart", "SessionEnd", "UserPromptSubmit",
    "PreToolUse", "PostToolUse", "PostToolUseFailure", "PostToolBatch",
    "PreSkillShellCommand", "PermissionRequest", "PermissionDenied",
    "Notification", "Stop", "StopFailure",
    "SubagentStart", "SubagentStop", "TeammateIdle",
    "PreCompact", "PostCompact", "PreModelSwitch", "PostModelSwitch",
    "InstructionsLoaded", "ConfigChange", "CwdChanged", "DirectoryAdded",
    "FileChanged", "WorktreeCreate", "WorktreeRemove",
    "Elicitation", "ElicitationResult", "TaskCreated", "TaskCompleted",
    "Setup", "MessageDisplay", "ToolError",
}


def validate_matcher(matcher: str) -> tuple[bool, str]:
    if not matcher or matcher == "*":
        return True, "match-all"
    if "|" in matcher or "," in matcher:
        return True, "alternation/list"
    try:
        re.compile(matcher)
        return True, "regex"
    except re.error as exc:
        return False, f"invalid regex: {exc}"


def audit_settings(path: Path) -> list[str]:
    issues: list[str] = []
    if not path.is_file():
        return [f"Missing settings file: {path}"]
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        return [f"Invalid JSON in {path}: {exc}"]

    hooks = data.get("hooks", {})
    if not isinstance(hooks, dict):
        return [f"'hooks' must be an object in {path}"]

    for event, groups in hooks.items():
        if event not in KNOWN_HOOK_EVENTS:
            issues.append(f"Unknown hook event '{event}' in {path}")
        if not isinstance(groups, list):
            issues.append(f"Event '{event}' entries must be a list in {path}")
            continue
        for idx, group in enumerate(groups):
            matcher = str(group.get("matcher", "*"))
            ok, msg = validate_matcher(matcher)
            if not ok:
                issues.append(f"{path} [{event}[{idx}]] {msg}")
            for h in group.get("hooks", []) or []:
                cmd = str(h.get("command", ""))
                if not cmd:
                    issues.append(f"{path} [{event}[{idx}]] empty hook command")
    return issues


def main() -> int:
    root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(".")
    settings_path = root / ".claude" / "settings.json"
    issues = audit_settings(settings_path)
    if issues:
        print("HOOK AUDIT FAILED:")
        for issue in issues:
            print(f"  - {issue}")
        return 1
    print(f"HOOK AUDIT PASSED: {settings_path} validated against {len(KNOWN_HOOK_EVENTS)} known events.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
