#!/usr/bin/env python3
"""Cross-agent installer for ai-agent-ecosystem-pack.

Supports Claude Code, Google Antigravity, Gemini CLI, OpenAI Codex, Cursor, VS Code/Copilot, Amp, Goose, OpenCode.
Sources:
- https://github.com/skillcreatorai/Awesome-Agent-Skills
- https://github.com/guanyang/antigravity-skills
- https://antigravity.google/docs/skills/
"""
from __future__ import annotations

import argparse
import os
import shutil
from pathlib import Path

TARGET_MAP = {
    "claude": (".claude/skills", "~/.claude/skills"),
    "antigravity": (".agents/skills", "~/.gemini/config/skills"),
    "gemini": (".gemini/skills", "~/.gemini/skills"),
    "codex": (".codex/skills", "~/.codex/skills"),
    "cursor": (".cursor/skills", "~/.cursor/skills"),
    "vscode": (".github/skills", "~/.github/skills"),
    "amp": (".amp/skills", "~/.amp/skills"),
    "goose": (".config/goose/skills", "~/.config/goose/skills"),
    "opencode": (".opencode/skills", "~/.opencode/skills"),
}


def find_skill_dirs(pack_root: Path, domain: str | None = None) -> list[Path]:
    skills_root = pack_root / "skills"
    found: list[Path] = []
    for skill_md in sorted(skills_root.rglob("SKILL.md")):
        if domain and domain not in skill_md.parts:
            continue
        found.append(skill_md.parent)
    return found


def install(pack_root: Path, target: str, scope: str, mode: str, dest_root: Path, domain: str | None, dry_run: bool) -> int:
    proj_rel, global_rel = TARGET_MAP[target]
    target_dir = (dest_root / proj_rel) if scope == "project" else Path(os.path.expanduser(global_rel))
    skill_dirs = find_skill_dirs(pack_root, domain=domain)
    print(f"Installing {len(skill_dirs)} skills -> {target_dir} (mode={mode}, dry_run={dry_run})")
    if not dry_run:
        target_dir.mkdir(parents=True, exist_ok=True)
    for src in skill_dirs:
        dst = target_dir / src.name
        if dry_run:
            print(f"  [DRY-RUN] {src.name} -> {dst}")
            continue
        if dst.exists() or dst.is_symlink():
            if dst.is_symlink() or dst.is_file():
                dst.unlink()
            else:
                shutil.rmtree(dst)
        if mode == "symlink":
            dst.symlink_to(src.resolve())
        else:
            shutil.copytree(src, dst)
    print("Done.")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Install curated AI agent skills into your coding harness.")
    parser.add_argument("--target", choices=sorted(TARGET_MAP.keys()), default="claude")
    parser.add_argument("--scope", choices=["project", "global"], default="project")
    parser.add_argument("--mode", choices=["copy", "symlink"], default="symlink")
    parser.add_argument("--dest", default=".", help="Project root when --scope=project")
    parser.add_argument("--domain", default=None, help="Optional domain folder filter (e.g. 01-software-engineering)")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    pack_root = Path(__file__).resolve().parent.parent
    return install(pack_root, args.target, args.scope, args.mode, Path(args.dest).resolve(), args.domain, args.dry_run)


if __name__ == "__main__":
    raise SystemExit(main())
