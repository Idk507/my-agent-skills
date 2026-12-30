---
name: skill-creator
description: "Author, scaffold, validate, and benchmark new portable Agent Skills (SKILL.md + scripts/ + references/). Do not use for editing unrelated app code."
domain: 02-ai-engineering
source: https://github.com/anthropics/skills/tree/main/skills/skill-creator
license: "Apache-2.0"
---
<!-- Attribution: Synthesized from anthropics/skills (https://github.com/anthropics/skills/tree/main/skills/skill-creator) | License: Apache-2.0 -->
# Skill Creator

> **Source**: [anthropics/skills](https://github.com/anthropics/skills/tree/main/skills/skill-creator) &nbsp;|&nbsp; **Domain**: `02-ai-engineering` &nbsp;|&nbsp; **License**: `Apache-2.0`

## Workflow
1. Run `python3 scripts/scaffold_skill.py <slug> <domain>` to generate a compliant folder structure.
2. Write trigger-focused YAML frontmatter (`name` <= 64 chars lowercase hyphenated, `description` <= 1,024 chars with "Use when..." and "Do not use when...").
3. Quote any bracketed placeholders (e.g., `"[TODO: ...]"`) so YAML never parses them as lists (per `anthropics/skills#239`).
4. Keep `SKILL.md` under 500 lines; move long guides into `references/` and deterministic steps into `scripts/`.
5. Run the pack-root validator (`python3 scripts/validate_pack.py` from repo root) and test activation routing against positive and negative prompts.
