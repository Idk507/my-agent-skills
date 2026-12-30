---
name: review
description: Run five-axis code review separating new defects from pre-existing base issues.
user-invocable-only: true
---
<!-- Source: https://github.com/addyosmani/agent-skills -->
Delegate to the `code-reviewer` subagent (and invoke `code-review-and-quality`). Label findings clearly (`Blocker`, `Should Fix`, `Nit`, `Optional`, `FYI`) and verify every claim against callers, guards, and tests.
