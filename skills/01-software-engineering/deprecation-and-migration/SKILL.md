---
name: deprecation-and-migration
description: "Plan compulsory vs. advisory deprecations, backward-compatible DB/API migrations, and zombie-code removal. Do not use for trivial formatting."
domain: 01-software-engineering
source: https://github.com/addyosmani/agent-skills
license: "MIT"
---
<!-- Attribution: Synthesized from addyosmani/agent-skills (https://github.com/addyosmani/agent-skills) | License: MIT -->
# Deprecation And Migration

> **Source**: [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) &nbsp;|&nbsp; **Domain**: `01-software-engineering` &nbsp;|&nbsp; **License**: `MIT`

## Protocol
- Treat unused code as liability.
- Execute DB schema changes using **Expand -> Dual-Write/Backfill -> Cutover -> Contract** so rollbacks stay safe.
- Document compulsory vs. advisory deprecations with sunset dates, migration codemods, and telemetry showing remaining callers before deletion.
