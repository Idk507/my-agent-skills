---
name: skill-eval-and-benchmarking
description: "Measure skill trigger precision, routing collisions, token budget impact, and task-completion lift. Do not use for ad-hoc prose edits."
domain: 02-ai-engineering
source: https://github.com/openai/plugins/blob/main/plugins/plugin-eval/skills/evaluate-skill/SKILL.md
license: "MIT"
---
<!-- Attribution: Synthesized from openai/plugins (https://github.com/openai/plugins/blob/main/plugins/plugin-eval/skills/evaluate-skill/SKILL.md) | License: MIT -->
# Skill Eval And Benchmarking

> **Source**: [openai/plugins](https://github.com/openai/plugins/blob/main/plugins/plugin-eval/skills/evaluate-skill/SKILL.md) &nbsp;|&nbsp; **Domain**: `02-ai-engineering` &nbsp;|&nbsp; **License**: `MIT`

## 3-Tier Evaluation Protocol
1. **Structural Tier**: validate YAML frontmatter, line/byte budgets, relative refs, and JSON manifests (`validate_pack.py`).
2. **Routing Tier**: test positive triggers (should activate) + near-miss negative triggers (should NOT activate) across all installed skills to catch description collisions.
3. **Execution Trace Tier**: compare baseline vs skill-enabled completion rates, tool-call efficiency, and token cost (`plugin-eval analyze/explain-budget/benchmark` pattern).
