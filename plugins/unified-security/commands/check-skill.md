---
name: check-skill
description: Statically inspect an untrusted third-party agent skill, plugin, hook, or MCP config before installation.
---
# /unified-security:check-skill

1. Work in a separate trusted workspace on a copied directory. Never execute the target skill's scripts or hooks.
2. Run `python3 scripts/check-skill-safety.py <target-skill-dir>` to flag suspicious instructions, outbound exfiltration cues, credential access, or overly broad tool permissions.
3. Follow up with `agents/skill-auditor.md` to review `SKILL.md`, `hooks/`, `mcp.json`, and any bundled scripts semantically.
4. Output a verdict (`allow`, `review-required`, or `reject`) with exact file and line citations.
