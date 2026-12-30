---
name: incremental-implementation
description: "Deliver features in thin, rollback-friendly vertical slices with test verification after every step. Do not use for pure architecture ideation."
domain: 01-software-engineering
source: https://github.com/addyosmani/agent-skills
license: "MIT"
---
<!-- Attribution: Synthesized from addyosmani/agent-skills (https://github.com/addyosmani/agent-skills) | License: MIT -->
# Incremental Implementation

> **Source**: [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) &nbsp;|&nbsp; **Domain**: `01-software-engineering` &nbsp;|&nbsp; **License**: `MIT`

## Workflow
1. Slice the approved spec into independently testable vertical increments (~100 changed lines target per slice).
2. Implement code + unit/integration test for slice N only.
3. Run the targeted test suite and linter; record actual output.
4. Commit or checkpoint before starting slice N+1.

## Anti-Rationalization Table
| Excuse | Rebuttal |
|---|---|
| "I'll build everything first, then test." | Multi-file debug sessions compound failures and hide root causes. |
| "Refactoring nearby code saves time." | Unrequested churn breaks reviewability and rollback safety. |

## Verification Gate
- Every slice builds cleanly and passes tests before moving on.
