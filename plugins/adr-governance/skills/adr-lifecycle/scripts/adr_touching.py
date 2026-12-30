#!/usr/bin/env python3
"""Pre-edit guard: checks if target file path(s) are governed by any accepted ADR.

Exit codes (per 0xDarkMatter/claude-mods):
  0  = ungoverned (no matching accepted ADR)
  3  = ADR directory not found
  10 = governed (read the reported ADR(s) before editing!)
"""
from __future__ import annotations

import argparse
import fnmatch
import json
from pathlib import Path

from adr_lint import ID_RE, parse_frontmatter


def find_governing(adr_dir: Path, target_paths: list[str]) -> dict[str, list[str]]:
    matches: dict[str, list[str]] = {}
    for path in sorted(adr_dir.glob("*.md")):
        m = ID_RE.match(path.name)
        if not m:
            continue
        text = path.read_text(encoding="utf-8")
        fm = parse_frontmatter(text)
        if not fm.get("status", "").lower().startswith("accepted"):
            continue
        # Simple bracket list parser for paths: [src/auth/*, api/*]
        raw_paths = fm.get("paths", "").strip("[] ")
        if not raw_paths:
            continue
        globs = [g.strip().strip("'\"") for g in raw_paths.split(",") if g.strip()]
        for tp in target_paths:
            if any(fnmatch.fnmatch(tp, g) for g in globs):
                matches.setdefault(tp, []).append(f"ADR-{m.group(1)} ({path.name})")
    return matches


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--dir", default="docs/adr")
    parser.add_argument("--json", action="store_true")
    parser.add_argument("paths", nargs="+")
    args = parser.parse_args()
    adr_dir = Path(args.dir)
    if not adr_dir.is_dir():
        return 3
    matches = find_governing(adr_dir, args.paths)
    if args.json:
        print(json.dumps({"governed": bool(matches), "matches": matches}, indent=2))
    elif matches:
        print("GOVERNING ADR(S) FOUND — READ BEFORE EDITING:")
        for tp, adrs in matches.items():
            print(f"  - {tp}: {', '.join(adrs)}")
    return 10 if matches else 0


if __name__ == "__main__":
    raise SystemExit(main())
