---
name: agent-testing-ladder
description: Enforce the 6-level testing ladder, TDD red-green-refactor, real-dependency integration tests, property-based checks, and test immutability during agentic builds. Use when implementing features, fixing bugs, or verifying agent output.
---

# Agent Testing Ladder

Never declare work complete on vibes or static inspection. Prove behavior with executable evidence at the appropriate rung of the ladder.

## Workflow

1. **Discover runners first:** Detect repo-native wrappers (`uv`, `pytest`, `npm`/`pnpm`, `make`, `go test`) before writing tests.
2. **Reproduce before fixing (RED):** For bugs, write or run a failing test first; for features, define exact input/output boundaries before implementation.
3. **Climb the 6 levels in order** (see `references/test-ladder.md`):
   - **L1 — Static gates:** Types, lint, build.
   - **L2 — Unit tests:** Pure logic, edge cases, exact inputs/outputs.
   - **L3 — Integration tests:** Real DB/queue/container boundaries over mocks where feasible.
   - **L4 — E2E / Journey tests:** Critical user flows (e.g., checkout/auth); **do not weaken assertions to pass**.
   - **L5 — Property-based tests:** Invariants under randomized inputs (`Hypothesis`, `fast-check`).
   - **L6 — Formal / Model checking (when warranted):** State/ordering invariants (e.g., TLA+) for concurrency, retries, or billing.
4. **Evidence gate:** Report exact commands run, exit status, and key failure/pass counts. Do not re-run identical passing commands without code changes.

## Anti-Rationalization

Consult `references/anti-rationalization.md` before skipping any level or modifying an existing test assertion.
