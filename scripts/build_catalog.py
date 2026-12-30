#!/usr/bin/env python3
"""Builds catalog.json from all skills, agents, commands, rules, hooks, and plugins in this pack."""
from __future__ import annotations

import json
from pathlib import Path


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


def build(root: Path) -> dict:
    catalog: dict = {"version": "1.0.0", "skills": [], "agents": [], "commands": [], "rules": [], "hooks": [], "plugins": []}

    for smd in sorted((root / "skills").rglob("SKILL.md")):
        fm = parse_frontmatter(smd.read_text(encoding="utf-8"))
        domain = smd.relative_to(root / "skills").parts[0]
        extras = sorted(str(p.relative_to(smd.parent)) for p in smd.parent.rglob("*") if p.is_file() and p != smd)
        catalog["skills"].append({
            "name": fm.get("name", smd.parent.name),
            "domain": domain,
            "path": str(smd.parent.relative_to(root)),
            "description": fm.get("description", ""),
            "source": fm.get("source", ""),
            "supporting_files": extras,
        })

    for af in sorted((root / "agents").rglob("*.md")):
        fm = parse_frontmatter(af.read_text(encoding="utf-8"))
        domain = af.relative_to(root / "agents").parts[0]
        catalog["agents"].append({
            "name": fm.get("name", af.stem),
            "domain": domain,
            "path": str(af.relative_to(root)),
            "model": fm.get("model", "inherit"),
            "description": fm.get("description", ""),
            "source": fm.get("source", ""),
        })

    for cf in sorted((root / ".claude" / "commands").glob("*.md")):
        fm = parse_frontmatter(cf.read_text(encoding="utf-8"))
        catalog["commands"].append({
            "name": "/" + fm.get("name", cf.stem),
            "path": str(cf.relative_to(root)),
            "description": fm.get("description", ""),
        })

    for rf in sorted((root / ".claude" / "rules").glob("*.md")):
        catalog["rules"].append({"name": rf.stem, "path": str(rf.relative_to(root))})

    for hf in sorted((root / ".claude" / "hooks" / "scripts").glob("*.py")):
        catalog["hooks"].append({"name": hf.stem, "path": str(hf.relative_to(root))})

    for pf in sorted((root / ".claude" / "plugins").glob("*.json")):
        catalog["plugins"].append({"name": pf.stem, "path": str(pf.relative_to(root))})

    catalog["standalone_plugins"] = []
    plugins_dir = root / "plugins"
    if plugins_dir.is_dir():
        for pdir in sorted(p for p in plugins_dir.iterdir() if p.is_dir()):
            manifest = pdir / ".claude-plugin" / "plugin.json"
            meta = json.loads(manifest.read_text(encoding="utf-8")) if manifest.exists() else {}
            p_skills = [p.parent.name for p in sorted(pdir.rglob("SKILL.md"))]
            p_agents = [p.stem for p in sorted(pdir.rglob("agents/*.md"))]
            p_cmds = ["/" + p.stem for p in sorted(pdir.rglob("commands/*.md"))]
            p_hooks = sorted(str(p.relative_to(pdir)) for p in pdir.rglob("hooks/*") if p.is_file() and "__pycache__" not in p.parts)
            catalog["standalone_plugins"].append({
                "name": meta.get("name", pdir.name),
                "version": meta.get("version", ""),
                "path": str(pdir.relative_to(root)),
                "description": meta.get("description", ""),
                "skills": p_skills,
                "agents": p_agents,
                "commands": p_cmds,
                "hooks": p_hooks,
            })

    return catalog


def main() -> int:
    root = Path(__file__).resolve().parent.parent
    data = build(root)
    (root / "catalog.json").write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    print(
        f"Built catalog.json: {len(data['skills'])} skills, {len(data['agents'])} agents, "
        f"{len(data['commands'])} commands, {len(data['rules'])} rules, "
        f"{len(data['hooks'])} hooks, {len(data['plugins'])} plugins."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
