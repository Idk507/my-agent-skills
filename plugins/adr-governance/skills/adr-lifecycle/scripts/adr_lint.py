#!/usr/bin/env python3
"""Strict ADR linter checking frontmatter, duplicate IDs, core sections, and bidirectional supersession.

Modeled on 0xDarkMatter/claude-mods (adr-ops/adr-lint.py).
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

VALID_STATUSES = {"proposed", "accepted", "deprecated", "rejected", "superseded"}
ID_RE = re.compile(r"^(\d{4})-[a-z0-9-]+\.md$")


def parse_frontmatter(text: str) -> dict[str, str]:
    if not text.startswith("---\n"):
        return {}
    end = text.find("\n---", 4)
    if end == -1:
        return {}
    out: dict[str, str] = {}
    for line in text[4:end].splitlines():
        if ":" in line and not line.startswith(" ") and not line.startswith("#"):
            k, v = line.split(":", 1)
            out[k.strip()] = v.strip().strip('"').strip("'")
    return out


def lint_dir(adr_dir: Path, strict: bool) -> list[str]:
    if not adr_dir.is_dir():
        return [f"ADR directory not found: {adr_dir}"]
    errors: list[str] = []
    records: dict[str, dict[str, str]] = {}
    seen_ids: dict[str, Path] = {}

    for path in sorted(adr_dir.glob("*.md")):
        if path.name.lower() in {"readme.md", "index.md", "template.md"}:
            continue
        m = ID_RE.match(path.name)
        if not m:
            errors.append(f"{path.name}: filename must match NNNN-kebab-case.md")
            continue
        adr_id = f"ADR-{m.group(1)}"
        if adr_id in seen_ids:
            errors.append(f"Duplicate ID {adr_id}: {path.name} and {seen_ids[adr_id].name}")
        seen_ids[adr_id] = path

        text = path.read_text(encoding="utf-8")
        fm = parse_frontmatter(text)
        records[adr_id] = fm
        status = fm.get("status", "").lower().split()[0] if fm.get("status") else ""
        if status not in VALID_STATUSES:
            errors.append(f"{path.name}: invalid or missing status '{fm.get('status', '')}'")
        if strict:
            if not fm.get("date"):
                errors.append(f"{path.name}: missing frontmatter 'date'")
            if "## Consequences" not in text and "### Consequences" not in text:
                errors.append(f"{path.name}: missing Consequences section")
            if not re.search(rf"^#\s+{adr_id}\b", text, re.MULTILINE):
                errors.append(f"{path.name}: heading must start with '# {adr_id}'")

    # Check bidirectional supersession
    for adr_id, fm in records.items():
        sup_new = fm.get("supersedes", "")
        if sup_new and sup_new.lower() not in {"null", "none", ""}:
            other = records.get(sup_new)
            if not other:
                errors.append(f"{adr_id}: supersedes unknown '{sup_new}'")
            elif other.get("superseded-by", "") != adr_id:
                errors.append(f"{adr_id} supersedes {sup_new}, but {sup_new} lacks superseded-by: {adr_id}")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Lint MADR 4.0.0 Architecture Decision Records.")
    parser.add_argument("--dir", default="docs/adr")
    parser.add_argument("--strict", action="store_true")
    args = parser.parse_args()
    errs = lint_dir(Path(args.dir), strict=args.strict)
    if errs:
        print("ADR LINT FAILED:")
        for e in errs:
            print(f"  - {e}")
        return 1
    print(f"ADR LINT PASSED: {args.dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
