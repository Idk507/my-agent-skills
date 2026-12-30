---
name: constraint-driven-development
description: "Establish CONSTRAINTS.md floor rules, measured ratchet metrics, and time-boxed exceptions before modifying a repo. Do not use for read-only Q&A."
domain: 01-software-engineering
source: https://github.com/addyosmani/agent-skills/blob/main/skills/constraint-driven-development/SKILL.md
license: "MIT"
---
<!-- Attribution: Synthesized from addyosmani/agent-skills (https://github.com/addyosmani/agent-skills/blob/main/skills/constraint-driven-development/SKILL.md) | License: MIT -->
# Constraint Driven Development

> **Source**: [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/blob/main/skills/constraint-driven-development/SKILL.md) &nbsp;|&nbsp; **Domain**: `01-software-engineering` &nbsp;|&nbsp; **License**: `MIT`

## 3-Step Intake Protocol
1. **Detect repo baseline first**: inspect stack, test runner, linter, formatter, CI workflow, and agent harness config before asking questions.
2. **Confirm 4 defaults**: scope (whole repo vs package), enforcement (`block` Floor rules vs `warn` metrics), ratchet strategy (measure-and-hold vs target), and fast check latency cap (`90s`).
3. **Write `CONSTRAINTS.md`** with Floor rules (no `@ts-ignore`, `eslint-disable`, `# noqa`, `# type: ignore`, no stub `Not implemented` throws, no skipped/deleted tests), Measured-not-yet-enforced table, and Exceptions table (Owner + Expires).

## Verification Gate
- `CONSTRAINTS.md` exists at repo root and is referenced from `CLAUDE.md` / `AGENTS.md`.
