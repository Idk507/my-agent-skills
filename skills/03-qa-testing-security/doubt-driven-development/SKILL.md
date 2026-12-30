---
name: doubt-driven-development
description: "Run adversarial fresh-context critique against non-trivial technical decisions before committing to them. Do not use for trivial typo fixes."
domain: 03-qa-testing-security
source: https://github.com/addyosmani/agent-skills
license: "MIT"
---
<!-- Attribution: Synthesized from addyosmani/agent-skills (https://github.com/addyosmani/agent-skills) | License: MIT -->
# Doubt Driven Development

> **Source**: [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) &nbsp;|&nbsp; **Domain**: `03-qa-testing-security` &nbsp;|&nbsp; **License**: `MIT`

## Checklist
- List the core assumptions behind the chosen design.
- Ask: *What breaks first under 10x load, partial outage, malformed input, or concurrent retries?*
- Verify hidden coupling, rollback difficulty, and security trust boundaries.
- Compare against at least one simpler alternative before proceeding.
