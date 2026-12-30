#!/usr/bin/env python3
"""PreToolUse hook: blocks destructive Bash commands and flags 12 security anti-patterns.

Sources:
- https://github.com/alirezarezvani/claude-skills (PreToolUse 12-pattern Edit/Write/MultiEdit guard)
- https://github.com/shanraisshan/claude-code-best-practice (hook event lifecycle)
- https://github.com/antigravity-plugins/agy-github (Turbo guardrail / encoded-command inspection)
- https://github.com/FlorianBruniaux/claude-code-ultimate-guide (Exit 2 blocking semantics)

Exit codes:
  0 = allow
  2 = block tool call (stderr message fed back to agent)
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

DESTRUCTIVE_BASH_PATTERNS = [
    (r"\brm\s+-[rRfF]*r[rRfF]*\s+(/|~|\$HOME)(\s|$)", "Destructive rm -rf targeting root or home"),
    (r"\b(curl|wget)\b[^|]*\|\s*(sh|bash|zsh)\b", "Piping remote script directly into shell"),
    (r"\bgit\s+push\b.*(--force|-f)\b", "Force push blocked by guardrail"),
    (r"\bgit\s+reset\s+--hard\b", "Hard git reset blocked by guardrail"),
    (r"-EncodedCommand\b|-enc\b", "Encoded PowerShell command requires manual review"),
    (r"\bchmod\s+777\b", "Overly permissive chmod 777 blocked"),
    (r"\bmkfs\.|\bdd\s+if=", "Low-level disk operation blocked"),
]

CODE_SECURITY_PATTERNS = [
    (r"subprocess\.(run|Popen|call|check_output)\([^)]*shell\s*=\s*True", "subprocess with shell=True (command injection risk)"),
    (r"\bos\.system\s*\(", "os.system() call (command injection risk)"),
    (r"\beval\s*\(", "eval() usage (code injection risk)"),
    (r"\bexec\s*\(", "exec() usage (code injection risk)"),
    (r"\.innerHTML\s*=", "innerHTML assignment (XSS risk)"),
    (r"\.outerHTML\s*=", "outerHTML assignment (XSS risk)"),
    (r"document\.write\s*\(", "document.write() (XSS risk)"),
    (r"dangerouslySetInnerHTML", "dangerouslySetInnerHTML (verify strict sanitization)"),
    (r"pickle\.loads?\s*\(", "pickle deserialization (RCE risk on untrusted data)"),
    (r"yaml\.load\s*\([^,)]*\)", "yaml.load() without SafeLoader (arbitrary object load risk)"),
    (r"verify\s*=\s*False", "TLS verification disabled (verify=False)"),
    (r"(AKIA[0-9A-Z]{16}|-----BEGIN (RSA |EC |OPENSSH )?PRIVATE KEY-----)", "Potential hardcoded secret or private key"),
]


def inspect_payload(payload: dict) -> list[str]:
    tool_name = str(payload.get("tool_name", ""))
    tool_input = payload.get("tool_input") or {}
    findings: list[str] = []

    if tool_name == "Bash":
        cmd = str(tool_input.get("command", ""))
        for pattern, msg in DESTRUCTIVE_BASH_PATTERNS:
            if re.search(pattern, cmd, re.IGNORECASE):
                findings.append(f"[Bash] {msg}")
    elif tool_name in {"Edit", "Write", "MultiEdit"}:
        blobs: list[str] = []
        for key in ("content", "new_string", "text"):
            if key in tool_input and tool_input[key]:
                blobs.append(str(tool_input[key]))
        for edit in tool_input.get("edits", []) or []:
            if isinstance(edit, dict) and edit.get("new_string"):
                blobs.append(str(edit["new_string"]))
        combined = "\n".join(blobs)
        for pattern, msg in CODE_SECURITY_PATTERNS:
            if re.search(pattern, combined):
                findings.append(f"[{tool_name}] {msg}")
    return findings


def main() -> int:
    import os
    if os.getenv("EMERGENCY_DISABLE_GUARD") == "1":
        return 0
    raw = sys.stdin.read().strip()
    if not raw:
        return 0
    try:
        payload = json.loads(raw)
    except json.JSONDecodeError:
        return 0

    try:
        findings = inspect_payload(payload)
    except Exception:
        return 0  # Fail OPEN on internal error (Codex CLI #41271 protection)
    if findings:
        sys.stderr.write("SECURITY GUARD BLOCKED ACTION:\n")
        for f in findings:
            sys.stderr.write(f"  - {f}\n")
        sys.stderr.write("Fix the issue or request explicit human override if genuinely safe.\n")
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
