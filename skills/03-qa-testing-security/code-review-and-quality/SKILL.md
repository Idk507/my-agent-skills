---
name: code-review-and-quality
description: "Conduct five-axis code review (correctness, security, performance, maintainability, tests) with severity labels and caller verification. Do not rubber-stamp diffs."
domain: 03-qa-testing-security
source: https://github.com/addyosmani/agent-skills
license: "MIT"
---
<!-- Attribution: Synthesized from addyosmani/agent-skills (https://github.com/addyosmani/agent-skills) | License: MIT -->
# Code Review And Quality

> **Source**: [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) &nbsp;|&nbsp; **Domain**: `03-qa-testing-security` &nbsp;|&nbsp; **License**: `MIT`

## Five-Axis Review
1. **Correctness**: edge cases, nullability, concurrency, boundary conditions.
2. **Security**: injection, authz, secrets, deserialization, CSRF/XSS.
3. **Performance**: N+1 queries, memory leaks, blocking I/O, unnecessary re-renders.
4. **Maintainability**: cohesion, naming, complexity, dead code.
5. **Tests**: happy path + error path coverage, determinism, meaningful assertions.

## Severity Labels
- `Blocker` (must fix), `Should Fix`, `Nit`, `Optional`, `FYI`.
- Separate newly introduced defects from pre-existing base issues; verify findings against callers/guards.
