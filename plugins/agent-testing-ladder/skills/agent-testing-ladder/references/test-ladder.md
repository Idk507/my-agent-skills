# The 6-Level Test Ladder

Climb from the cheapest, fastest signal to the deepest invariant check. Do not skip lower rungs when upper rungs fail.

## L1 — Static Gates
- **Goal:** Catch syntax, type, import, lint, and build errors before runtime.
- **Examples:** `ruff check`, `mypy`/`pyright`, `tsc --noEmit`, `eslint`, `npm run build`.

## L2 — Unit Tests
- **Goal:** Verify pure business logic, edge cases, boundary values, and error paths.
- **Rule:** Assert exact inputs/outputs. Avoid testing private implementation details.

## L3 — Integration Tests
- **Goal:** Verify real boundaries (SQL/SQLite/PostgreSQL, queues, HTTP routers, filesystem).
- **Rule:** Prefer real/ephemeral instances (e.g., in-memory SQLite, Testcontainers, FastAPI `TestClient`) over mocks. Reserve mocks for external paid/side-effectful third-party APIs.

## L4 — E2E / Journey Tests
- **Goal:** Verify critical user-facing flows end to end (auth, checkout, primary workflows).
- **Rule:** Never weaken or delete an E2E assertion to make a build green.

## L5 — Property-Based Tests
- **Goal:** Uncover edge cases via randomized input generation against invariants.
- **Tools:** `Hypothesis` (Python), `fast-check` (TypeScript/JS).
- **Good invariants:** Round-trip serialization, idempotency, monotonicity, schema preservation, no crashes on valid domain inputs.

## L6 — Formal / Model Checking (When Warranted)
- **Goal:** Prove state-machine, concurrency, retry, or ordering invariants where exhaustive testing falls short.
- **Tools:** TLA+ or lightweight state-machine models for distributed/billing/lock logic.
