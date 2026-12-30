---
name: using-agent-skills
description: "Meta-router selecting the smallest matching skill, subagent, command, or hook for a task. Do not bypass domain verification gates."
domain: 02-ai-engineering
source: https://github.com/addyosmani/agent-skills
license: "MIT"
---
<!-- Attribution: Synthesized from addyosmani/agent-skills (https://github.com/addyosmani/agent-skills) | License: MIT -->
# Using Agent Skills

> **Source**: [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) &nbsp;|&nbsp; **Domain**: `02-ai-engineering` &nbsp;|&nbsp; **License**: `MIT`

## Routing Protocol
1. Check whether the request matches a single deterministic script -> run CLI directly.
2. Match against installed skill descriptions (progressive disclosure); load only the needed `SKILL.md`.
3. If the task requires isolated context or parallel specialized reviews -> delegate to `agents/`.
4. Enforce `CONSTRAINTS.md` and `PreToolUse` / `Stop` hooks consistently.
