---
name: probity-tdd-enforcement
description: "Use to enforce transcript-backed TDD guardrails (successor to tdd-guard) preventing production writes without failing tests and blocking destructive commands."
domain: 03-qa-testing-security
source: https://github.com/nizos/probity
license: "MIT"
---
<!-- Attribution: Synthesized from nizos/probity (successor to nizos/tdd-guard) -->
# Probity TDD & Command Guardrails

## Built-In Rule Patterns (`nizos/probity`)
- `enforceTdd()` — requires a failing test before writing production code, minimal implementation to turn green, and optional refactor pass.
- `forbidCommandPattern()` — blocks unsafe shell invocations before execution.
- `requireCommand()` — mandates test/typecheck runs before commit/PR actions.
- `forbidContentPattern()` — blocks secrets, stubs, or lint-suppression comments (`@ts-ignore`, `# noqa`).

## Migration Note
`nizos/tdd-guard` directs all new projects to **`nizos/probity`**, which reads agent session transcripts directly without per-framework test reporters and works safely with parallel sessions.
