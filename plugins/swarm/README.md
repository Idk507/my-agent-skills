# Swarm Plugin for Claude Code

Packages a token-efficient `/swarm` workflow, read-only `scout` and `verifier` subagents, and a starter `PreToolUse` guardrail hook.

## Usage

### Load locally for testing
```bash
claude --plugin-dir ./plugins/swarm
```

### Run the workflow
Inside Claude Code:
```text
/swarm <task, bug, or feature goal>
```

## Components
- **Skill:** `/swarm` (`skills/swarm/SKILL.md`)
- **Subagents:** `scout` (read-only search & summarize) and `verifier` (diff audit & test runner)
- **Hook:** Blocks edits to `.env` / `secrets.*` files via `PreToolUse` (`hooks/hooks.json`)
