---
name: multi-agent-orchestration
description: "Design cost-aware multi-agent fan-out, worktree isolation, bounded loops, and self-improving memory/skill extraction. Do not use for single-step queries."
domain: 02-ai-engineering
source: https://github.com/rmyndharis/antigravity-skills
license: "MIT"
---
<!-- Attribution: Synthesized from rmyndharis/antigravity-skills (https://github.com/rmyndharis/antigravity-skills) | License: MIT -->
# Multi Agent Orchestration

> **Source**: [rmyndharis/antigravity-skills](https://github.com/rmyndharis/antigravity-skills) &nbsp;|&nbsp; **Domain**: `02-ai-engineering` &nbsp;|&nbsp; **License**: `MIT`

## Patterns
- **Parallel Fan-Out**: delegate >= 2 independent read/review tracks concurrently; merge findings in a single orchestrator pass.
- **Worktree Isolation**: run concurrent mutating coding subagents in isolated Git worktrees (`isolation: "worktree"`).
- **Bounded Loop Contract**: specify max iterations, independent verifier, stop condition, and escalation path (`bounded-loop-contract.md`).
- **Self-Improvement Loop**: review session trajectories (`memory-analyst`), extract repeatable patterns (`skill-extractor`), and validate before promotion.
