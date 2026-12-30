#!/usr/bin/env python3
"""v2 pack validator: checks JSON, YAML frontmatter, budgets, duplicates, relative refs, and Python syntax across skills/ AND plugins/."""
from __future__ import annotations

import ast
import json
import re
import sys
from pathlib import Path

MAX_SKILL_LINES = 500
MAX_SKILL_BYTES = 46080
EXCLUDED_PARTS = {".git", ".claude/worktrees", "__pycache__", "node_modules"}


def is_excluded(path: Path, root: Path) -> bool:
    rel_posix = path.relative_to(root).as_posix()
    return any(rel_posix == p or rel_posix.startswith(p + "/") or f"/{p}/" in f"/{rel_posix}/" for p in EXCLUDED_PARTS)


def parse_frontmatter(text: str) -> dict[str, str] | None:
    if not text.startswith("---\n"):
        return None
    end = text.find("\n---", 4)
    if end == -1:
        return None
    out: dict[str, str] = {}
    for line in text[4:end].splitlines():
        if ":" in line and not line.startswith(" ") and not line.startswith("#"):
            k, v = line.split(":", 1)
            out[k.strip()] = v.strip().strip('"').strip("'")
    return out


def main() -> int:
    root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent
    errors: list[str] = []
    seen_skills: dict[str, Path] = {}
    seen_agents: dict[str, Path] = {}

    for jf in sorted(root.rglob("*.json")):
        if is_excluded(jf, root):
            continue
        try:
            json.loads(jf.read_text(encoding="utf-8"))
        except Exception as exc:
            errors.append(f"Invalid JSON: {jf.relative_to(root)} ({exc})")

    for pf in sorted(root.rglob("*.py")):
        if is_excluded(pf, root):
            continue
        try:
            ast.parse(pf.read_text(encoding="utf-8"), filename=str(pf))
        except SyntaxError as exc:
            errors.append(f"Python syntax error: {pf.relative_to(root)} ({exc})")

    for smd in sorted(root.rglob("SKILL.md")):
        if is_excluded(smd, root):
            continue
        rel = smd.relative_to(root)
        raw = smd.read_text(encoding="utf-8")
        if len(raw.splitlines()) > MAX_SKILL_LINES:
            errors.append(f"{rel}: exceeds {MAX_SKILL_LINES} lines")
        if len(raw.encode("utf-8")) > MAX_SKILL_BYTES:
            errors.append(f"{rel}: exceeds {MAX_SKILL_BYTES} bytes")
        fm = parse_frontmatter(raw)
        if not fm or not fm.get("name") or not fm.get("description"):
            errors.append(f"{rel}: missing YAML frontmatter name/description")
            continue
        name = fm["name"]
        if name in seen_skills:
            errors.append(f"Duplicate skill '{name}': {rel} vs {seen_skills[name]}")
        seen_skills[name] = rel
        for ref in re.findall(r"`((?:scripts|references|templates)/[A-Za-z0-9._/-]+)`", raw):
            if not (smd.parent / ref).exists():
                errors.append(f"{rel}: broken relative reference '{ref}'")

    agent_files = list(sorted((root / "agents").rglob("*.md"))) + list(sorted((root / "plugins").rglob("agents/*.md")))
    for af in agent_files:
        rel = af.relative_to(root)
        fm = parse_frontmatter(af.read_text(encoding="utf-8"))
        if not fm or not fm.get("name") or not fm.get("description"):
            errors.append(f"{rel}: agent missing frontmatter")
            continue
        name = fm["name"]
        if name in seen_agents:
            errors.append(f"Duplicate agent '{name}': {rel} vs {seen_agents[name]}")
        seen_agents[name] = rel

    plugin_manifests = list(sorted((root / "plugins").glob("*/.claude-plugin/plugin.json")))
    if errors:
        print(f"V2 VALIDATION FAILED ({len(errors)} errors):")
        for e in errors:
            print(f"  - {e}")
        return 1
    print(f"V2 VALIDATION PASSED: {len(seen_skills)} skills, {len(seen_agents)} agents, {len(plugin_manifests)} standalone plugins, 0 errors.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
