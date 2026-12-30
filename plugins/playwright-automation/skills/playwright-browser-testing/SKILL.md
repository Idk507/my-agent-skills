---
name: playwright-browser-testing
description: "Use when writing, running, debugging, or healing Playwright E2E browser tests or automating browser verification across Claude Code, Codex, or Antigravity. Do not use for backend-only unit tests."
domain: 03-qa-testing-security
source: https://github.com/microsoft/playwright-cli
license: "MIT"
---
<!-- Attribution: Synthesized from microsoft/playwright-mcp, microsoft/playwright-cli, Playwright Test Agents, anthropics/skills (webapp-testing), and alirezarezvani/claude-skills (playwright-pro) -->
# Playwright Browser Testing & Automation

## Choosing the Right Mode (Token & Speed Matrix)
| Task | Recommended Interface | Why |
|---|---|---|
| Interactive exploration / debugging live app | `@playwright/mcp` (`mcpServers.playwright`) | Persistent structured accessibility snapshots; fewer turns on complex multi-step flows |
| CI / Codex / shell-only or quick single-flow checks | `@playwright/cli` (`playwright-cli open/snapshot/click`) | Small per-call context footprint; writes traces to `.playwright-cli/traces/` |
| Full spec -> test -> heal pipeline | Playwright Test Agents (`npx playwright init-agents --loop=claude\|codex\|vscode`) | Separates `planner`, `generator`, and `healer` responsibilities |
| Local dev server + Python verification | `scripts/with_server_safe.py` | Safe server startup/teardown without `shell=True` command injection |

## Locator Priority (Strict)
1. `getByRole()` (accessible role + name)
2. `getByLabel()`
3. `getByText()`
4. `getByPlaceholder()`
5. `getByTestId()`
6. `page.locator()` (CSS/XPath — last resort only)

## Golden Rules & Anti-Patterns
- **Never** use `page.waitForTimeout()` — use web-first assertions (`expect(locator).toBeVisible()`) that auto-retry.
- **Never** silently accept `healer` diffs that mark a failing test `.skip` or weaken a specific locator (`Pay` -> generic button). Treat those as review blockers.
- Isolate tests (fresh browser context, no shared mutable DB/session state); configure `baseURL`, `retries: 2` in CI (`0` locally), `trace: 'on-first-retry'`.
- Assert zero unexpected `console.error` and uncaught `pageerror` events.
- Token-cost caveat: CLI saves per-call schema tokens, but very long multi-step flows can take 2x more turns than MCP (monitor with `token-usage-telemetry`).
- Clean old traces: `find .playwright-cli/traces -mtime +7 -delete`.

## Safe Server Wrapper
Use `python3 scripts/with_server_safe.py --server "npm run dev" --port 5173 -- python3 test_script.py` (fixes `anthropics/skills#1021` by avoiding `shell=True` and terminating the full process group cleanly).
