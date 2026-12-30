---
name: orchestrate
description: Execute Command -> Agent -> Skill workflow orchestration template.
user-invocable-only: true
---
<!-- Source: https://github.com/shanraisshan/claude-code-best-practice -->
1. Clarify missing parameters concisely (if any).
2. Delegate focused research/execution to the matching subagent in `agents/` (keeping context isolated).
3. Load the domain skill from `skills/` to execute the structured workflow and verify output against `CONSTRAINTS.md`.
