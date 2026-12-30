---
name: context-engineering
description: "Structure rules files, pack high-signal context, manage token budgets, and prevent context rot across long sessions. Do not use for binary file parsing."
domain: 02-ai-engineering
source: https://github.com/addyosmani/agent-skills
license: "MIT"
---
<!-- Attribution: Synthesized from addyosmani/agent-skills (https://github.com/addyosmani/agent-skills) | License: MIT -->
# Context Engineering

> **Source**: [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) &nbsp;|&nbsp; **Domain**: `02-ai-engineering` &nbsp;|&nbsp; **License**: `MIT`

## Guidelines
- Keep `CLAUDE.md` under 200 lines; use glob-scoped `.claude/rules/*.md` (`paths:`) for domain rules.
- Compact intentionally around ~50% context fill; keep active work under 40% to avoid the "dumb zone".
- Summarize tool outputs into structured key facts instead of dumping full logs into context.
- Use bounded-loop contracts (`attempt budget`, `separate verifier`, `escalation criteria`) for autonomous workflows.
