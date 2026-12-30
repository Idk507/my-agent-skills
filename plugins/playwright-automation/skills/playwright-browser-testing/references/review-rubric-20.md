# Playwright 20-Item Anti-Pattern Review Rubric

Score 1–10; flag every Critical item as a merge blocker.

## Critical (7)
1. Hardcoded `waitForTimeout()` / `sleep()` instead of web-first assertions.
2. Non-retrying assertions (`expect(await loc.textContent())` instead of `expect(loc).toHaveText()`).
3. Shared mutable state between tests (order-dependent suite).
4. Silent `.skip` / `.fixme` introduced by auto-healer to hide real app regression.
5. Hardcoded plaintext credentials or production URLs in specs.
6. Brittle XPath / deep nth-child CSS selectors when semantic role/label exists.
7. Zero assertions (navigation-only smoke test with no business-rule check).

## Warning (6)
8. Missing `console.error` / `pageerror` listener.
9. Missing `trace: 'on-first-retry'` or screenshot-on-failure config.
10. Over-mocking internal APIs under test (mock external third-party services only).
11. Weak assertion on heading visibility only (`toBeVisible()` on `<h1>` instead of workflow outcome).
12. `seed.spec.ts` bloat leaking unrelated setup across generated specs.
13. Missing explicit timeout/readiness check when launching local dev server.

## Info (7)
14. Inline repeated login flow instead of `storageState` / `test.extend()` fixture.
15. Inconsistent `baseURL` usage across specs.
16. Uncleaned `.playwright-cli/traces/` artifacts older than 7 days.
17. Missing mobile viewport check for responsive critical paths.
18. Missing accessibility assertion (role/label check or axe scan).
19. Tests exceeding ~60s due to redundant UI setup steps.
20. Typo-prone package reference (verify exact `@playwright/mcp` and `@playwright/cli`).
