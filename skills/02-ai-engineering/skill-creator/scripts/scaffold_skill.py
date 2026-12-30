#!/usr/bin/env python3
"""Scaffold a portable Agent Skill directory following agentskills.io & Antigravity specs."""
from __future__ import annotations

import sys
from pathlib import Path


def main() -> int:
    if len(sys.argv) < 2:
        print("Usage: python3 scaffold_skill.py <skill-slug> [output-dir]")
        return 1
    slug = sys.argv[1].strip().lower().replace("_", "-")
    out_root = Path(sys.argv[2]) if len(sys.argv) > 2 else Path(".")
    skill_dir = out_root / slug
    (skill_dir / "scripts").mkdir(parents=True, exist_ok=True)
    (skill_dir / "references").mkdir(parents=True, exist_ok=True)
    template = f"""---
name: {slug}
description: "Use when [trigger condition]. Do not use when [negative trigger]."
license: MIT
---
# {slug}

## Workflow
1. "[TODO: Step 1]"
2. "[TODO: Step 2]"

## Verification Gate
- "[TODO: Measurable check proving completion]"
"""
    (skill_dir / "SKILL.md").write_text(template, encoding="utf-8")
    print(f"Scaffolded {skill_dir / 'SKILL.md'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
