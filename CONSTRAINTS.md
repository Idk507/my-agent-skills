# Engineering Constraints (CONSTRAINTS.md)

<!-- Pattern adapted from https://github.com/addyosmani/agent-skills/blob/main/skills/constraint-driven-development/SKILL.md -->

## Intake Defaults
- **Scope**: Whole repository (configurable per package in monorepos).
- **Enforcement mode**: `block` on Floor rules; `warn` on Measured-not-yet-enforced metrics.
- **Ratchet strategy**: Measure-and-hold (prevent regressions on existing baselines).
- **Verification latency cap**: 90 seconds for fast pre-commit / stop-gate checks.

## Floor Rules (Non-Negotiable — Zero Tolerance)
1. No newly introduced `@ts-ignore`, `@ts-expect-error` (without ticket), `eslint-disable`, `# noqa`, or `# type: ignore`.
2. No stub implementations such as `throw new Error("Not implemented")`, `pass # TODO`, or hardcoded fake returns in production paths.
3. No skipped (`it.skip`, `@pytest.mark.skip`), commented-out, or deleted tests without explicit rationale and approval.
4. No plaintext secrets, API keys, OAuth tokens, or private keys committed to git or echoed into logs.
5. No unsafe shell execution (`subprocess.*(..., shell=True)` with interpolated input, `eval`, `exec`, unescaped SQL string formatting).

## Measured Metrics (Ratchet Thresholds)
| Metric | Target | Current Baseline | Gate Action |
|---|---|---|---|
| Web LCP | `<= 2.5s` (poor `> 4.0s`) | `[measure on first run]` | Warn / Fail CI |
| Web INP | `<= 200ms` (poor `> 500ms`) | `[measure on first run]` | Warn / Fail CI |
| Web CLS | `<= 0.1` (poor `> 0.25`) | `[measure on first run]` | Warn / Fail CI |
| Lighthouse Performance | `>= 90` | `[measure on first run]` | Warn |
| Lighthouse Accessibility | `100` automated + manual checks | `[measure on first run]` | Block release |
| Lighthouse SEO | `>= 95` | `[measure on first run]` | Warn |
| Lighthouse Best Practices | `>= 95` | `[measure on first run]` | Warn |
| Unit/Integration Test Pass Rate | `100%` | `[measure on first run]` | Block merge |

## Exceptions Log
| Rule | Path / Scope | Owner | Expires | Justification |
|---|---|---|---|---|
| _None_ | — | — | — | Add time-boxed exceptions here with owner and expiry date. |
