---
name: spec-driven-development
description: "Write SPEC.md (or delta SPEC-<change>.md) with scope, contracts, edge cases, and acceptance criteria before coding. Do not use for trivial one-line typo fixes."
domain: 01-software-engineering
source: https://github.com/addyosmani/agent-skills
license: "MIT"
---
<!-- Attribution: Synthesized from addyosmani/agent-skills (https://github.com/addyosmani/agent-skills) | License: MIT -->
# Spec Driven Development

> **Source**: [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) &nbsp;|&nbsp; **Domain**: `01-software-engineering` &nbsp;|&nbsp; **License**: `MIT`

## Workflow
1. Check existing `SPEC.md` and `CONSTRAINTS.md`; if requirements are ambiguous, run `interview-me` first (one question at a time).
2. Create `SPEC.md` (new work) or `SPEC-<change>.md` (delta on shipped features) containing:
   - Version & status header
   - Problem statement & measurable goals
   - Explicit **Out of Scope / Deferred** list
   - Data / API contracts & error semantics
   - Edge cases & failure modes
   - Verification criteria (exact commands/metrics)
3. Pause for human approval before implementation.

## Anti-Rationalization Table
| Excuse | Rebuttal |
|---|---|
| "This is too simple to spec." | Simple tasks drift fastest on hidden edge cases; a 15-line spec prevents a rewrite. |
| "I'll write the spec after coding." | That documents accidental choices instead of verifying intent. |

## Verification Gate
- File saved with non-empty Goals, Out of Scope, Contracts, and Verification Criteria.
