---
paths:
  - "**/tests/**"
  - "**/*.test.*"
  - "**/*.spec.*"
---
# Rule: Testing & Anti-Rationalization Baseline

<!-- Source: https://github.com/addyosmani/agent-skills -->

- Follow Red -> Green -> Refactor.
- Prefer **DAMP over DRY** in tests: keep each test readable and self-contained.
- **Beyoncé Rule**: If you liked a behavior, put a test on it.
- Never delete, `.skip`, or weaken an assertion solely to turn CI green.
- Include both happy-path and boundary/error-path coverage with deterministic fixtures (no unseeded randomness, no flaky wall-clock sleeps).
