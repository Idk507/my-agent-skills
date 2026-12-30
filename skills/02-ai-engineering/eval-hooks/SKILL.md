---
name: eval-hooks
description: "Audit and validate agent hook configurations across all 34 hook events, matchers, exit-2 semantics, and 7 config scopes. Do not use for frontend CSS reviews."
domain: 02-ai-engineering
source: https://github.com/FlorianBruniaux/claude-code-ultimate-guide/blob/main/examples/skills/eval-hooks/SKILL.md
license: "MIT"
---
<!-- Attribution: Synthesized from FlorianBruniaux/claude-code-ultimate-guide (https://github.com/FlorianBruniaux/claude-code-ultimate-guide/blob/main/examples/skills/eval-hooks/SKILL.md) | License: MIT -->
# Eval Hooks

> **Source**: [FlorianBruniaux/claude-code-ultimate-guide](https://github.com/FlorianBruniaux/claude-code-ultimate-guide/blob/main/examples/skills/eval-hooks/SKILL.md) &nbsp;|&nbsp; **Domain**: `02-ai-engineering` &nbsp;|&nbsp; **License**: `MIT`

## 7 Config Scan Scopes
1. Managed policy settings
2. `~/.claude/settings.json`
3. `.claude/settings.json`
4. `.claude/settings.local.json`
5. Plugin `hooks/hooks.json`
6. Skill frontmatter `hooks:` (supports `once: true`)
7. Subagent frontmatter `hooks:` (`Stop` becomes `SubagentStop`)

## Matcher & Exit Semantics
- `*` / empty / omitted = match all; exact or `|` / `,` list; otherwise unanchored JS regex.
- All matching hooks run **in parallel** — keep scripts stateless and safe for concurrent execution.
- `Exit 2` blocks the action and sends stderr back to the agent as feedback.

## Execution
Run `python3 .claude/hooks/scripts/eval_hooks_validator.py`.
