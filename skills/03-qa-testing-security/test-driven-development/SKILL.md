---
name: test-driven-development
description: "Apply Red-Green-Refactor, test pyramid discipline, DAMP over DRY, and the Beyoncé Rule to new code and bug fixes. Do not skip tests to ship faster."
domain: 03-qa-testing-security
source: https://github.com/addyosmani/agent-skills
license: "MIT"
---
<!-- Attribution: Synthesized from addyosmani/agent-skills (https://github.com/addyosmani/agent-skills) | License: MIT -->
# Test Driven Development

> **Source**: [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) &nbsp;|&nbsp; **Domain**: `03-qa-testing-security` &nbsp;|&nbsp; **License**: `MIT`

## Cycle
1. **Red**: write a failing test reproducing the requirement or bug; confirm it fails for the right reason.
2. **Green**: write minimal code to pass the test.
3. **Refactor**: clean up duplication/naming while keeping tests green.

## Anti-Rationalization Table
| Excuse | Rebuttal |
|---|---|
| "Manual testing proved it works." | Manual checks regress silently on the next PR. |
| "Writing mocks is too hard." | Hard-to-test code signals tightly coupled boundaries that need cleanup. |

## Verification Gate
- Show actual test runner output with zero skipped/deleted assertions.
