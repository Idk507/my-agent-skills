---
name: shipping-and-launch
description: "Execute pre-launch checklists, feature-flag staged rollouts, parallel reviewer sign-off, and rollback readiness. Do not use for early brainstorming."
domain: 01-software-engineering
source: https://github.com/addyosmani/agent-skills
license: "MIT"
---
<!-- Attribution: Synthesized from addyosmani/agent-skills (https://github.com/addyosmani/agent-skills) | License: MIT -->
# Shipping And Launch

> **Source**: [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) &nbsp;|&nbsp; **Domain**: `01-software-engineering` &nbsp;|&nbsp; **License**: `MIT`

## Launch Gate (Parallel Review Fan-Out)
Before declaring ship-ready, run in parallel:
1. `code-reviewer` — five-axis correctness & maintainability review
2. `security-auditor` — OWASP/secrets/auth review
3. `test-engineer` — coverage & flake check
4. `web-performance-auditor` — CWV/bundle delta (for web changes)

## Rollout Checklist
- Feature flag owner + cleanup date recorded.
- Canary/staged rollout thresholds & rollback command tested.
- Monitoring dashboard & on-call alert links verified.
