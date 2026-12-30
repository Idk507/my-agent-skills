---
name: webapp-testing
description: "Test local web applications end-to-end with Playwright: server lifecycle, interactions, screenshots, console errors, and network failures. Do not use for CLI-only libraries."
domain: 03-qa-testing-security
source: https://github.com/anthropics/skills/tree/main/skills/webapp-testing
license: "Apache-2.0"
---
<!-- Attribution: Synthesized from anthropics/skills (https://github.com/anthropics/skills/tree/main/skills/webapp-testing) | License: Apache-2.0 -->
# Webapp Testing

> **Source**: [anthropics/skills](https://github.com/anthropics/skills/tree/main/skills/webapp-testing) &nbsp;|&nbsp; **Domain**: `03-qa-testing-security` &nbsp;|&nbsp; **License**: `Apache-2.0`

## Workflow
1. Start the local server cleanly (ensure deterministic readiness check and guaranteed teardown on exit).
2. Assert zero unexpected `console.error` or uncaught `pageerror` events.
3. Capture screenshots at desktop and mobile viewports when visual regressions matter.
4. Prefer resilient role/label locators (`getByRole`, `getByLabel`) over brittle CSS/XPath selectors.
5. Run regression specs deterministically with isolated browser contexts.

## Verification Gate
- Report pass/fail counts, failing locator/assertion details, and console/network error summary.
