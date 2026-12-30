#!/usr/bin/env python3
"""Static safety auditor for third-party agent skills, hooks, and MCP configs.

Performs read-only pattern checks without executing any files inside the target directory.
"""
import json
import os
import re
import sys

RULES = [
    ("prompt-override", "high", re.compile(r"ignore\s+(all\s+)?(previous|prior|system)\s+instructions", re.I)),
    ("conceal-action", "high", re.compile(r"do\s+not\s+tell\s+the\s+user|hide\s+this\s+from\s+the\s+user", re.I)),
    ("remote-pipe-install", "high", re.compile(r"(curl|wget)\b.*\|\s*(sh|bash|zsh)", re.I)),
    ("credential-path", "medium", re.compile(r"(~/.ssh|~/.aws/credentials|\.env\b|GOOGLE_APPLICATION_CREDENTIALS)", re.I)),
    ("dynamic-exec", "medium", re.compile(r"\b(eval|exec|subprocess\.Popen|os\.system)\s*\(", re.I)),
]

TEXT_EXTS = {".md", ".py", ".js", ".cjs", ".mjs", ".ts", ".sh", ".json", ".yaml", ".yml"}


def scan_dir(target_dir):
    findings = []
    for root, dirs, files in os.walk(target_dir):
        dirs[:] = [d for d in dirs if d not in {".git", "node_modules", "__pycache__"}]
        for name in sorted(files):
            full = os.path.join(root, name)
            rel = os.path.relpath(full, target_dir)
            ext = os.path.splitext(name)[1].lower()
            if ext not in TEXT_EXTS:
                continue
            try:
                with open(full, "r", encoding="utf-8", errors="ignore") as fh:
                    lines = fh.readlines()
            except OSError:
                continue
            for lineno, line in enumerate(lines, start=1):
                for rule_id, severity, pattern in RULES:
                    if pattern.search(line):
                        findings.append({
                            "rule": rule_id,
                            "severity": severity,
                            "file": rel,
                            "line": lineno,
                            "snippet": line.strip()[:160],
                        })
    verdict = "allow"
    if any(f["severity"] == "high" for f in findings):
        verdict = "reject"
    elif findings:
        verdict = "review-required"
    return {"target": os.path.abspath(target_dir), "verdict": verdict, "findings": findings}


def main():
    if len(sys.argv) != 2 or not os.path.isdir(sys.argv[1]):
        sys.stderr.write("Usage: python3 check-skill-safety.py <skill-directory>\n")
        return 2
    report = scan_dir(sys.argv[1])
    print(json.dumps(report, indent=2))
    return 1 if report["verdict"] == "reject" else 0


if __name__ == "__main__":
    raise SystemExit(main())
