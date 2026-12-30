---
name: code-simplification
description: "Reduce code complexity safely applying Chesterton's Fence and the Rule of 500 while preserving behavior. Do not use for greenfield specs."
domain: 01-software-engineering
source: https://github.com/addyosmani/agent-skills
license: "MIT"
---
<!-- Attribution: Synthesized from addyosmani/agent-skills (https://github.com/addyosmani/agent-skills) | License: MIT -->
# Code Simplification

> **Source**: [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) &nbsp;|&nbsp; **Domain**: `01-software-engineering` &nbsp;|&nbsp; **License**: `MIT`

## Rules
- **Chesterton's Fence**: before removing any guard, retry, or weird branch, explain why it was originally written.
- **Rule of 500**: keep modules/files cohesive and maintainable; split files exceeding ~500 lines along natural domain boundaries.
- Replace deep nesting with early returns; delete dead code and speculative abstractions.
- Run tests before AND after every refactor step; keep behavior identical.
