---
name: documentation-and-adrs
description: "Write Architecture Decision Records (ADRs), detect doc-vs-code drift via git history, and maintain append-only changelogs. Do not invent undocumented behavior."
domain: 05-docs-technical-writing
source: https://github.com/addyosmani/agent-skills
license: "MIT"
---
<!-- Attribution: Synthesized from addyosmani/agent-skills (https://github.com/addyosmani/agent-skills) | License: MIT -->
# Documentation And Adrs

> **Source**: [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) &nbsp;|&nbsp; **Domain**: `05-docs-technical-writing` &nbsp;|&nbsp; **License**: `MIT`

## ADR Template
- **Status**: Proposed | Accepted | Deprecated | Superseded by ADR-XXXX
- **Context**: technical constraints, business drivers, and options considered
- **Decision**: exact choice made and why
- **Consequences**: trade-offs, operational risks, and revisit triggers

## Drift Audit
- Compare last-modified commit dates of source files vs. docs; report `"can't tell"` when history is shallow/unordered.
- Append new releases to `CHANGELOG.md` rather than rewriting historical entries.
