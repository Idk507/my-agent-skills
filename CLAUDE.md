# Project Agent Instructions (CLAUDE.md)

<!-- Primary architectural reference: https://github.com/shanraisshan/claude-code-best-practice -->
<!-- Target ceiling: < 200 lines to prevent context rot ("dumb zone" begins ~40% context fill). -->

## Architecture & Precedence
- Follow **Command -> Subagent -> Skill** orchestration: slash commands enter workflows, subagents isolate context with scoped tool allowlists, and skills load progressive instructions on demand.
- Memory hierarchy (highest precedence first): `settings.local.json` > `.claude/settings.json` > `~/.claude/settings.json`.
- Always check `CONSTRAINTS.md` before modifying code, tests, linters, or CI pipelines.

## Context Budgeting Rules
- Keep working context **< 40%** fill (experienced target **< 30%**; run `/compact <focus>` around ~50%, `/clear` between unrelated tasks).
- Prefer `/rewind` (double-Esc) over correcting failed attempts in-context.
- Offload large docs/specs to `references/` inside skill folders; keep every `SKILL.md` **under 500 lines** (Antigravity hard read cap: 800 lines / 45 KiB).
- "Choose the smallest interface" (`FlorianBruniaux/claude-code-ultimate-guide`):
  - Deterministic local command -> CLI script
  - Reusable instructions + files -> Skill
  - Isolated context + role -> Subagent
  - Lifecycle event enforcement -> Hook
  - Distributable bundle -> Plugin
  - Typed remote service -> MCP server

## Verification Gates (Non-Negotiable)
<important if="modifying code, configs, or infrastructure">
- Run relevant tests/linters/typechecks and show actual output before claiming completion.
- Never add `@ts-ignore`, `eslint-disable`, `# noqa`, `# type: ignore`, stub `Not implemented` throws, or skipped tests to silence failures.
- For UI/web changes, verify Core Web Vitals targets (`LCP <= 2.5s`, `INP <= 200ms`, `CLS <= 0.1`) and accessibility (WCAG 2.1 AA) with live tools where available.
- Before shipping, run `/ship` to fan out `code-reviewer`, `security-auditor`, `test-engineer`, and `web-performance-auditor` in parallel.
</important>

## Domain Navigation
- `skills/01-software-engineering/` — SDLC, frontend, React/Next.js, Vercel, Cloudflare, Netlify, Neon, Stripe, Better Auth, Web Quality.
- `skills/02-ai-engineering/` — Agent design, MCP builder, RAG, Gemini API/Live, OpenAI Agents/docs, Hugging Face, skill authoring, evals.
- `skills/03-qa-testing-security/` — Playwright E2E, TDD, security auditing (Trail of Bits), OWASP, Semgrep/YARA, compliance (SOC 2, ISO 27001, EU AI Act).
- `skills/04-data-science-analytics/` — DuckDB, SQL/Postgres optimization, Excel/CSV, DeepMind scientific databases, experimentation.
- `skills/05-docs-technical-writing/` — DOCX/PDF/PPTX workflows, ADRs, API docs, writing guidelines, internal comms, doc co-authoring.
- `skills/06-business-product-marketing/` — Product management, PRDs, SEO/AEO, marketing/CRO, finance/DCF, C-level review, Figma/Resend.
- `agents/` — Isolated subagent personas with scoped `tools`, `model`, `maxTurns`, and preloaded `skills`.
- `.claude/commands/` — User-invoked workflow entry points (never auto-fired by the model).
- `.claude/hooks/` — `PreToolUse`, `PostToolUse`, `Stop`, and audit/logging lifecycle hooks.
- `.claude/rules/` — Auto-loaded and glob-scoped (`paths:`) policy rules.
