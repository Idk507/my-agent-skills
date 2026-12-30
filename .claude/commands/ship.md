---
name: ship
description: Parallel pre-launch review fanning out code, security, test, and web-perf auditors.
user-invocable-only: true
---
<!-- Source: https://github.com/addyosmani/agent-skills -->
Invoke `shipping-and-launch` and launch **in parallel**:
1. `code-reviewer`
2. `security-auditor`
3. `test-engineer`
4. `web-performance-auditor` (for web/frontend changes)
Synthesize their outputs into a single **GO / NO-GO** table with blocking items, rollback plan, and feature-flag state.
