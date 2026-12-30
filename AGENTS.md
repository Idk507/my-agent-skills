# Cross-Agent Instructions (AGENTS.md)

<!-- Portable mirror for OpenAI Codex, Google Antigravity, Gemini CLI, Cursor, VS Code Copilot, Goose, OpenCode -->
<!-- Sources: https://github.com/shanraisshan/claude-code-best-practice | https://antigravity.google/docs/skills/ | https://github.com/guanyang/antigravity-skills -->

## Skill Discovery Paths
| Agent / Harness | Project Scope | Global Scope |
|---|---|---|
| Claude Code | `.claude/skills/` | `~/.claude/skills/` |
| Google Antigravity | `.agents/skills/` (compat: `.agent/skills/`) | `~/.gemini/config/skills/` (wins over `~/.agents/skills/`) |
| Gemini CLI | `.gemini/skills/` | `~/.gemini/skills/` |
| OpenAI Codex | `.codex/skills/` (plugins: `.codex-plugin/`) | `$CODEX_HOME/skills/` |
| Cursor | `.cursor/skills/` | `~/.cursor/skills/` |
| VS Code / Copilot | `.github/skills/` | User profile skills dir |
| Amp | `.amp/skills/` | `~/.amp/skills/` |
| Goose | `.config/goose/skills/` | `~/.config/goose/skills/` |
| OpenCode | `.opencode/skills/` | `~/.opencode/skills/` |

## Core Working Protocol
1. Read `CONSTRAINTS.md` before editing source code or tests.
2. Load only the skill(s) matching the active task; rely on progressive disclosure (`name` + `description` at startup, full `SKILL.md` on match).
3. Enforce anti-rationalization & verification gates: never skip tests, suppress errors, or claim unverified completion.
4. Keep `SKILL.md` under 500 lines; place deep references in `references/` and deterministic helpers in `scripts/`.
5. Use `scripts/install_pack.py --target <agent> --scope <project|global>` to symlink or copy this pack safely.
