# Rule: Context Budgeting & Progressive Disclosure

<!-- Sources: https://github.com/shanraisshan/claude-code-best-practice | https://github.com/FlorianBruniaux/claude-code-ultimate-guide | https://antigravity.google/docs/skills/ -->

1. **Skill ceiling**: Every `SKILL.md` must stay under **500 lines** (hard read budget in Antigravity: 800 lines / 45 KiB). Move verbose schemas, examples, and checklists into `references/`.
2. **Description ceiling**: Keep skill `description` concise and trigger-focused (Antigravity recommended: <= 1,024 chars; Claude Code cap: 1,536 chars). Include explicit "Use when..." and "Do not use when..." clauses.
3. **Avoid the dumb zone**: Summarize or `/compact` around ~50% context fill; keep active sessions < 40% whenever possible.
4. **Smallest interface principle**: Don't spawn a subagent for a one-line grep; don't write an MCP server for a local deterministic CLI script.
5. **Skill hygiene**: Audit hooks with `eval_hooks_validator.py` and skill metadata with `scripts/validate_pack.py` before committing.
